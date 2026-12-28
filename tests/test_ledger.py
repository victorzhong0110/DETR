"""Use short-lived scratch repositories, never edit the actual project records."""
import json
import os
from pathlib import Path
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.env = os.environ.copy()
        self.env.pop("DETR_RUN", None)
        self.env.update(GIT_AUTHOR_NAME="Test", GIT_AUTHOR_EMAIL="test@example.org",
                        GIT_COMMITTER_NAME="Test", GIT_COMMITTER_EMAIL="test@example.org")
        for f in ("ledger.py", "experiment_log.py", ".gitattributes", ".gitignore", "main.py"):
            shutil.copy(ROOT / f, self.root / f)
        self.plan = json.loads((ROOT / "experiments/plans/recorder.json").read_bytes())
        self.plan["inputs"] = {"source": "main.py"}
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        self.git("init", "-q")
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.base = self.git("rev-parse", "HEAD")
        self.runs = self.root / "experiments" / "runs"

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, env=self.env, text=True).strip()

    def cli(self, *args, rc=0):
        result = subprocess.run([PY, "ledger.py", *args], cwd=self.root, env=self.env,
                                capture_output=True, timeout=30)
        self.assertEqual(result.returncode, rc, result.stderr[-1300:])
        return result

    def execute(self, *args, rc=0, parent=None):
        ids = set(self.runs.glob("*"))
        extra = ["--parent", parent] if parent else []
        ret = self.cli("run", "--plan", "plan.json", *extra, "--", *args, rc=rc)
        d, = set(self.runs.glob("*")) - ids
        return d, ret, json.loads((d / "end.json").read_bytes())

    def test_historical_rank_array_preserves_payload(self):
        self.execute(PY, "-c", "import experiment_log as l; l.emit('rank', rank=[0.2, 0.9]); l.emit('rank', rank_scores=[0.1])")
        query = self.cli("query", "SELECT rank,json_extract(payload,'$.rank') FROM events ORDER BY rowid")
        self.assertEqual(query.stdout.decode().splitlines()[1:], ["None\t[0.2,0.9]", "0\t0"])

    def test_raw_bytes_failure_review_parent_and_sql(self):
        d, result, end = self.execute(PY, "-c",
            r"import os,sys;os.write(1,b'\xff\r\n\0');os.write(2,b'error\r');sys.exit(17)", rc=17)
        self.assertEqual(end["status"], "failed")
        self.assertEqual(end["returncode"], 17)
        self.assertEqual(result.stdout, b"\xff\r\n\0")
        self.assertEqual((d / "streams/stdout-000000.bin").read_bytes(), result.stdout)
        self.assertEqual((d / "streams/stderr-000000.bin").read_bytes(), b"error\r")
        self.assertEqual((d / "plan.json").read_bytes(), (self.root / "plan.json").read_bytes())
        self.cli("note", d.name, "invalid", "fixture exited 17")
        second, _, end = self.execute(PY, "-c",
            "import experiment_log as r; r.emit('loss',loss=1.5, step=0)", parent=d.name)
        self.assertEqual(end["status"], "completed")
        self.cli("note", second.name, "worse", "test label, no model")
        self.cli("note", second.name, "no_gain", "append a correction")
        self.cli("verify", "--base", self.base)
        self.cli("index")
        with sqlite3.connect(self.root / ".git/experiments.sqlite") as db:
            self.assertEqual(db.execute("SELECT count(*) FROM notes").fetchone()[0], 3)
            self.assertEqual(db.execute("SELECT parent,outcome FROM runs WHERE id=?", (second.name,)).fetchone(),
                             (d.name, "no_gain"))
            self.assertEqual(db.execute("SELECT phase,step FROM events").fetchone(), ("loss", 0))
        self.assertIn(b"failed", self.cli("query").stdout)
        self.assertFalse(self.git("status", "--porcelain"))

    def test_interrupted_and_missing_command(self):
        d, _, end = self.execute(PY, "-c", "import os,signal; os.kill(os.getpid(), signal.SIGTERM)", rc=143)
        self.assertEqual((end["status"], end["returncode"]), ("interrupted", -15))
        d, _, end = self.execute("./missing-command", rc=1)
        self.assertEqual(end["status"], "launch_error")
        self.assertIn(b"FileNotFoundError", (d / "recorder-error.txt").read_bytes())
        self.cli("verify")

    def test_crash_recovery_and_exclusion(self):
        child = subprocess.Popen([PY, "ledger.py", "run", "--plan", "plan.json", "--", PY,
                                  "-c", "import time;print('started',flush=True);time.sleep(0.8)"],
                                 cwd=self.root, env=self.env, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            self.assertEqual(child.stdout.readline(), b"started\n")
            d, = self.runs.glob("*")
            self.cli("recover", d.name, "too early", rc=1)
            child.kill()
            child.wait(timeout=5)
            time.sleep(1)
            self.cli("verify", rc=1)
            self.cli("recover", d.name, "injected kill")
            end = json.loads((d / "end.json").read_bytes())
            self.assertEqual(end["status"], "incomplete")
            self.assertIsNone(end["returncode"])
            self.assertEqual((d / "streams/stdout-000000.bin").read_bytes(), b"started\n")
            self.cli("recover", d.name, "never overwrite", rc=1)
            self.cli("verify")
        finally:
            if child.poll() is None:
                child.kill()
            child.communicate(timeout=5)

    def test_modified_inputs_and_tampering(self):
        d, _, end = self.execute(PY, "-c", "open('main.py','a').write('# drift')", rc=1)
        self.assertEqual(end["status"], "invalid")
        self.assertFalse(end["inputs_unchanged"])
        self.assertFalse(end["code_unchanged"])
        self.assertEqual(self.git("diff", "--name-only"), "main.py")
        before = self.git("rev-parse", "HEAD")
        (d / "inputs.jsonl").write_bytes(b"changed")
        self.git("add", ".")
        self.git("commit", "-qm", "simulate tamper")
        self.cli("verify", rc=1)
        self.cli("verify", "--base", before, rc=1)
        self.git("rm", "-qr", "experiments")
        self.git("commit", "-qm", "simulate deletion")
        self.cli("verify", "--base", before, rc=1)

    def test_direct_training_blocked_and_dirty_preflight(self):
        p = subprocess.run([PY, "main.py"], env=self.env, cwd=self.root, capture_output=True)
        self.assertIn(b"ledger.py run", p.stderr)
        (self.root / "untracked").touch()
        self.cli("run", "--plan", "plan.json", "--", PY, "-c", "pass", rc=1)
        self.assertFalse(self.runs.exists())

    def test_large_binary_and_timestamp_order(self):
        d, _, end = self.execute(PY, "-c",
            "import os,sys;sys.stdout.buffer.write(bytes(range(256))*33000);sys.stdout.flush();os.write(2,b'x')")
        parts = sorted((d / "streams").glob("stdout-*.bin"))
        self.assertGreater(len(parts), 1)
        self.assertEqual(b"".join(p.read_bytes() for p in parts), bytes(range(256)) * 33000)
        pos = {"stdout": 0, "stderr": 0}
        last = 0
        for row in (d / "streams/order.jsonl").read_text().splitlines():
            t, stream, offset, size = json.loads(row)
            self.assertGreaterEqual(t, last)
            last = t
            self.assertEqual(pos[stream], offset)
            pos[stream] += size
        self.assertEqual(pos, {"stdout": 256 * 33000, "stderr": 1})
        self.assertEqual(end["status"], "completed")

    def test_sync_to_bare_origin_and_rebuild(self):
        with tempfile.TemporaryDirectory() as where:
            self.git("init", "-q", "--bare", where)
            self.git("remote", "add", "origin", where)
            self.cli("run", "--sync", "--plan", "plan.json", "--", PY, "-c", "raise SystemExit(9)", rc=9)
            self.assertEqual(self.git("rev-parse", "HEAD"), self.git("ls-remote", "origin", "HEAD").split()[0])
            d, = self.runs.glob("*")
            self.assertEqual(json.loads((d / "end.json").read_bytes())["returncode"], 9)
            self.cli("note", d.name, "invalid", "test fixture")
            self.cli("sync")
            self.assertEqual(self.git("rev-parse", "HEAD"), self.git("ls-remote", "origin", "HEAD").split()[0])
            self.cli("verify")

    @unittest.skipUnless(shutil.which("git-lfs"), "Git LFS unavailable")
    def test_lfs_binary_restore_on_fresh_clone(self):
        with tempfile.TemporaryDirectory() as remote, tempfile.TemporaryDirectory() as other:
            self.git("init", "-q", "--bare", remote)
            self.git("remote", "add", "origin", remote)
            self.git("lfs", "install", "--local")
            self.cli("run", "--sync", "--plan", "plan.json", "--", PY, "-c",
                     "import os,pathlib; p=pathlib.Path(os.environ['DETR_RUN'])/'outputs'/'a.pth';"
                     "p.write_bytes(bytes(range(256))*100)")
            d, = self.runs.glob("*")
            path = (d / "outputs/a.pth").relative_to(self.root)
            self.assertIn("oid sha256:", self.git("show", "HEAD:" + str(path)))
            self.git("clone", "-q", remote, other)
            self.git("-C", other, "lfs", "install", "--local")
            self.git("-C", other, "lfs", "pull")
            self.assertEqual((Path(other) / path).read_bytes(), bytes(range(256))*100)
            subprocess.run([PY, "ledger.py", "verify"], cwd=other, env=self.env, check=True, capture_output=True)

    def test_missing_input_and_nonfinite_trace(self):
        self.plan["inputs"] = {"missing": "does-not-exist"}
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        self.git("commit", "-qam", "missing data fixture")
        d, _, end = self.execute(PY, "-c", "raise RuntimeError()", rc=1)
        self.assertEqual(end["status"], "input_error")
        self.assertIsNone(end["returncode"])
        self.assertFalse((d / "streams").exists())
        (self.root / "does-not-exist").write_bytes(b"data")
        self.git("add", ".")
        self.git("commit", "-qm", "supply data")
        d, _, end = self.execute(PY, "-c", "import experiment_log as r; r.emit('loss', loss=float('nan'));raise SystemExit(1)",
                                 rc=1, parent=d.name)
        self.assertEqual(json.loads(next((d / "outputs").glob("events-*")).read_bytes())["loss"], "nan")
        self.cli("verify")


if __name__ == "__main__":
    unittest.main()
