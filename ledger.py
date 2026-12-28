"""Append-only experiment records. Standard library, Python 3.10+, macOS/Linux."""
import argparse
import contextlib
import datetime as dt
import fcntl
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import re
import selectors
import signal
import sqlite3
import subprocess
import sys
import time
import traceback
import uuid

ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "experiments" / "runs"
FIELDS = ("kind", "question", "baseline", "change", "dataset", "split", "metric",
          "decision_rule", "stop_rule")
OUTCOMES = ("improved", "no_gain", "worse", "inconclusive", "invalid", "engineering")
SID = re.compile(r"\d{8}T\d{6}Z-[0-9a-f]{12}")
SAFE_ENV = ("CUDA_VISIBLE_DEVICES", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "CUBLAS_WORKSPACE_CONFIG", "PYTORCH_ENABLE_MPS_FALLBACK", "PYTHONHASHSEED",
            "PYTORCH_MPS_HIGH_WATERMARK_RATIO", "PYTHONUNBUFFERED")


def utc():
    return dt.datetime.now(dt.timezone.utc)


def new_id():
    return utc().strftime("%Y%m%dT%H%M%SZ") + "-" + uuid.uuid4().hex[:12]


def encoded(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode()


def create(path, data):
    with path.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())


def read(path):
    return json.loads(path.read_bytes())


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def gitdir():
    return Path(git("rev-parse", "--absolute-git-dir"))


def commit(path, msg):
    # Only this run, never other work already staged by the operator.
    rel = str(path.relative_to(ROOT))
    git("add", "-f", "--", rel)
    git("commit", "--only", "-m", msg, "--", rel)
    if git("status", "--porcelain", "--", rel):
        raise RuntimeError(f"archive incomplete, inspect {rel}")


def digest(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return {"bytes": p.stat().st_size, "sha256": h.hexdigest()}


def files(root):
    if root.is_symlink():
        raise ValueError(f"symlink not archived: {root}")
    if root.is_file():
        yield root
    elif root.is_dir():
        for path in sorted(root.iterdir()):
            yield from files(path)
    else:
        raise FileNotFoundError(str(root))


def manifest(d):
    result = {}
    for path in files(d):
        name = path.relative_to(d).as_posix()
        if name != "end.json" and not name.startswith("notes/"):
            result[name] = digest(path)
    return result


def input_inventory(plan, dest):
    with dest.open("xb") as f:
        for role, path in sorted(plan["inputs"].items()):
            src = Path(path)
            if src.resolve() == ROOT or src.resolve() in RUNS.resolve().parents or src.resolve() == RUNS or dest.parent in src.resolve().parents:
                raise ValueError("inputs must be isolated from run records")
            n = 0
            for item in files(src):
                f.write(encoded({"role": role, "file": str(item), **digest(item)}))
                n += 1
            if not n:
                raise ValueError(f"empty input: {path}")


def validate(plan):
    for field in FIELDS:
        if not isinstance(plan.get(field), str) or not plan[field].strip():
            raise ValueError(f"missing plan field: {field}")
    if type(plan.get("seed")) is not int:
        raise ValueError("integer seed required")
    if not isinstance(plan.get("inputs"), dict) or not all(
            isinstance(p, str) and p.strip() for p in plan["inputs"].values()):
        raise ValueError("inputs must map roles to files or directories")


def machine():
    info = {"python": sys.version, "executable": sys.executable,
            "platform": platform.platform(), "machine": platform.machine(),
            "cpu_count": os.cpu_count(),
            "packages": sorted((str(d.name), d.version) for d in importlib.metadata.distributions()),
            "env": {k: os.environ[k] for k in SAFE_ENV if k in os.environ}}
    try:
        info["gpu"] = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,driver_version,memory.total", "--format=csv"],
            stderr=subprocess.STDOUT, timeout=8, text=True)
    except (OSError, subprocess.SubprocessError) as e:
        info["gpu_probe"] = type(e).__name__
    return info


@contextlib.contextmanager
def locked():
    # Hold in both the recorder and the child; SIGKILL cannot leave a stale PID lock.
    with (gitdir() / "ledger.lock").open("a+b") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("another experiment is active in this worktree") from None
        yield lock.fileno()


def capture(d, argv, lockfd, meta):
    env = dict(os.environ, DETR_RUN=str(d), PYTHONUNBUFFERED="1")
    logdir = d / "streams"
    logdir.mkdir()
    stamp = time.monotonic_ns()
    signals = []
    proc = None

    def forward(number, _frame):
        signals.append([time.monotonic_ns() - stamp, number])
        if proc is not None:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(proc.pid, number if len(signals) == 1 else signal.SIGKILL)

    old = {s: signal.signal(s, forward) for s in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)}
    try:
        with selectors.DefaultSelector() as sel, (logdir / "order.jsonl").open("xb", buffering=0) as order:
            proc = subprocess.Popen(argv, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.PIPE, env=env, start_new_session=True, pass_fds=(lockfd,))
            for source, name, screen in [(proc.stdout, "stdout", sys.stdout),
                                         (proc.stderr, "stderr", sys.stderr)]:
                sel.register(source, selectors.EVENT_READ, (name, screen))
            if signals:
                with contextlib.suppress(ProcessLookupError):
                    os.killpg(proc.pid, signals[0][1])
            positions = {"stdout": 0, "stderr": 0}
            while sel.get_map():
                for key, _ in sel.select(timeout=0.5):
                    name, screen = key.data
                    raw = os.read(key.fd, 65536)
                    if not raw:
                        sel.unregister(key.fileobj)
                        key.fileobj.close()
                        continue
                    offset = positions[name]
                    observed = time.monotonic_ns() - stamp
                    part = offset // (8 * 1024 * 1024)
                    with (logdir / f"{name}-{part:06d}.bin").open("ab") as out:
                        out.write(raw)
                    order.write(encoded([observed, name, offset, len(raw)]))
                    positions[name] += len(raw)
                    with contextlib.suppress(OSError):
                        screen.buffer.write(raw)
                        screen.flush()
            return proc.wait()
    finally:
        if proc is not None and proc.poll() is None:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(proc.pid, signal.SIGKILL)
            proc.wait()
        for s, handler in old.items():
            signal.signal(s, handler)
        meta["signals_ns"] = signals
        meta["child_elapsed_ns"] = time.monotonic_ns() - stamp


def finish(d, meta):
    meta.update(ended=utc().isoformat(), files=manifest(d))
    create(d / "end.json", encoded(meta))
    commit(d, f"Seal {d.name} ({meta['status']})")
    print(f"{d.name}   {meta['status']}   {git('rev-parse','HEAD')}", file=sys.stderr)


def existing(run):
    if not SID.fullmatch(run) or not (RUNS / run / "start.json").is_file():
        raise ValueError("unknown run ID")
    return RUNS / run


def launch(args, lockfd):
    argv = args.argv
    if argv[:1] == ["--"]:
        argv = argv[1:]
    if not argv:
        raise ValueError("provide a command after --")
    if git("status", "--porcelain", "--untracked-files=all"):
        raise RuntimeError("commit code and plan first; recover incomplete runs before starting")
    if any(not (d / "end.json").is_file() for d in RUNS.glob("*/")):
        raise RuntimeError("unsealed run: inspect and recover first")
    if args.sync:
        verify()
    raw_plan = Path(args.plan).read_bytes()
    plan = json.loads(raw_plan)
    validate(plan)
    if plan.get("status") == "proposal-only":
        raise ValueError("freeze a separate executable plan before running this hypothesis")
    if args.parent:
        existing(args.parent)
    rid = new_id()
    d = RUNS / rid
    started = {"id": rid, "schema": 1, "parent": args.parent, "started": utc().isoformat(),
               "argv": argv, "cwd": str(ROOT), "source_commit": git("rev-parse", "HEAD"),
               "source_tree": git("rev-parse", "HEAD^{tree}"), "machine": machine(),
               "launch_env": {"DETR_RUN": str(d), "PYTHONUNBUFFERED": "1"},
               "recorder_argv": sys.orig_argv}
    d.mkdir(parents=True)
    create(d / "plan.json", raw_plan)
    create(d / "start.json", encoded(started))
    commit(d, f"Register {rid} before execution")
    registration = git("rev-parse", "HEAD")
    if args.sync:
        # A failed upload must not leave a local registration looking like a launched job.
        try:
            push_current()
        except (OSError, RuntimeError, subprocess.SubprocessError):
            create(d / "recorder-error.txt", traceback.format_exc().encode())
            finish(d, {"status": "registration_error", "returncode": None})
            raise
    print(f"registered {rid}", file=sys.stderr, flush=True)
    meta = {"returncode": None, "status": "recorder_error"}
    (d / "outputs").mkdir()
    phase = "input"
    try:
        input_inventory(plan, d / "inputs.jsonl")
        phase = "execute"
        code = capture(d, argv, lockfd, meta)
        meta["returncode"] = code
        meta["status"] = ("interrupted" if meta["signals_ns"] or code < 0
                          else "failed" if code else "completed")
        phase = "verify"
        input_inventory(plan, d / "inputs.after.jsonl")
        meta["inputs_unchanged"] = digest(d / "inputs.jsonl") == digest(d / "inputs.after.jsonl")
        meta["code_unchanged"] = registration == git("rev-parse", "HEAD") and not git("status", "--porcelain", "--untracked-files=all", "--",
                                         ".", f":(exclude)experiments/runs/{rid}/**")
        if not meta["inputs_unchanged"] or not meta["code_unchanged"]:
            meta["status"] = "invalid"
    except BaseException as exc:
        meta["status"] = ("interrupted" if isinstance(exc, KeyboardInterrupt) else
                          "input_error" if phase == "input" else
                          "launch_error" if phase == "execute" and isinstance(exc, FileNotFoundError)
                          else "recorder_error")
        meta["error_phase"] = phase
        create(d / "recorder-error.txt", traceback.format_exc().encode())
        traceback.print_exc()
    finish(d, meta)
    if args.sync:
        sync()
    if meta["status"] == "completed":
        return 0
    code = meta["returncode"]
    return 128 - code if code and code < 0 else code or 1


def review(d, outcome, text):
    if not text.strip():
        raise ValueError("provide observations, evidence and reason")
    if not (d / "end.json").is_file() or git("status", "--porcelain", "--", str(d)):
        raise ValueError("seal and commit all raw evidence first")
    verify_one(d)
    (d / "notes").mkdir(exist_ok=True)
    path = d / "notes" / (new_id() + ".json")
    create(path, encoded({"at": utc().isoformat(), "outcome": outcome, "text": text}))
    commit(path, f"Annotate {d.name} ({outcome})")


def recover(d, why):
    if (d / "end.json").exists() or not why.strip():
        raise ValueError("only an unsealed run can be recovered, with an explanation")
    if git("diff", "HEAD", "--", str(d / "start.json"), str(d / "plan.json")):
        raise ValueError("registration has been altered")
    finish(d, {"status": "incomplete", "returncode": None, "recovery_reason": why,
               "end_time_is_recovery": True})


def verify_one(d):
    if d.is_symlink() or not d.is_dir() or not SID.fullmatch(d.name):
        raise ValueError(f"unexpected entry {d}")
    start = read(d / "start.json")
    if start["id"] != d.name or start["schema"] != 1:
        raise ValueError(f"invalid identity {d.name}")
    if start["parent"]:
        existing(start["parent"])
    validate(read(d / "plan.json"))
    if not (d / "end.json").is_file():
        raise ValueError(f"unsealed run {d.name}")
    end = read(d / "end.json")
    if end["files"] != manifest(d):
        raise ValueError(f"changed or missing evidence {d.name}; check Git LFS checkout too")
    if end["status"] == "completed" and not (
        end["returncode"] == 0 and end["code_unchanged"] and end["inputs_unchanged"]
    ):
        raise ValueError("inconsistent completed run")
    for p in (d / "notes").glob("*"):
        if p.suffix != ".json" or not SID.fullmatch(p.stem) or read(p)["outcome"] not in OUTCOMES:
            raise ValueError(f"bad annotation {p}")


def verify(base=None):
    # Also catch an entire removed folder even if its old manifest is no longer present.
    history = git("log", "--no-renames", "--diff-filter=MDTR", "--format=%H", "-1",
                  "--", "experiments/runs")
    if history:
        raise ValueError(f"non-append-only change at {history}")
    if base:
        delta = git("diff", "--no-renames", "--name-status", base, "HEAD", "--",
                    "experiments/runs").splitlines()
        for change in delta:
            if not change.startswith("A\t"):
                raise ValueError(f"existing evidence cannot be edited or deleted: {change}")
    if git("status", "--porcelain", "--", "experiments/runs"):
        raise ValueError("uncommitted experiment records")
    for d in sorted(RUNS.glob("*")):
        verify_one(d)


def push_current():
    branch = git("symbolic-ref", "--short", "HEAD")
    target = f"refs/heads/{branch}"
    head = git("rev-parse", "HEAD")
    if git("ls-files", "--", "experiments/runs/**/*.pth", "experiments/runs/**/*.pt",
           "experiments/runs/**/*.npz", "experiments/runs/**/*.pkl"):
        git("lfs", "push", "origin", branch)
    git("push", "origin", f"HEAD:{target}")
    if git("ls-remote", "--heads", "origin", target).split()[:1] != [head]:
        raise RuntimeError("remote head not confirmed; retain the local worktree")
    print("confirmed on origin", branch, head, file=sys.stderr)


def sync():
    if git("status", "--porcelain"):
        raise RuntimeError("commit or isolate unrelated work before syncing")
    verify()
    push_current()


def index(db):
    db.executescript("""
    CREATE TABLE runs(id TEXT PRIMARY KEY, started TEXT, status TEXT, rc INTEGER,
       outcome TEXT, parent TEXT, kind TEXT, question TEXT, baseline TEXT, change TEXT,
       dataset TEXT, split TEXT, seed INTEGER, metric TEXT, decision_rule TEXT, stop_rule TEXT,
       source_commit TEXT, source_tree TEXT, argv TEXT, ended TEXT);
    CREATE TABLE notes(id TEXT, at TEXT, outcome TEXT, text TEXT);
    CREATE TABLE files(id TEXT, path TEXT, bytes INTEGER, sha256 TEXT);
    CREATE TABLE events(id TEXT, at TEXT, phase TEXT, rank INTEGER, epoch INTEGER,
       step INTEGER, payload TEXT);
    """)
    for d in sorted(RUNS.glob("*")):
        a = read(d / "start.json")
        plan = read(d / "plan.json")
        end = read(d / "end.json") if (d / "end.json").exists() else {}
        notes = sorted((read(p) for p in (d / "notes").glob("*.json")), key=lambda n: n["at"])
        row = [d.name, a["started"], end.get("status", "unsealed"), end.get("returncode"),
               notes[-1]["outcome"] if notes else "unreviewed", a["parent"],
               *(plan[k] for k in FIELDS[:6]), plan["seed"], *(plan[k] for k in FIELDS[6:]),
               a["source_commit"], a["source_tree"], json.dumps(a["argv"]), end.get("ended")]
        db.execute("INSERT INTO runs VALUES(" + ",".join("?" for _ in row) + ")", row)
        db.executemany("INSERT INTO notes VALUES (?,?,?,?)",
                       ((d.name, n["at"], n["outcome"], n["text"]) for n in notes))
        db.executemany("INSERT INTO files VALUES (?,?,?,?)",
                       ((d.name, p, x["bytes"], x["sha256"]) for p, x in end.get("files", {}).items()))
        for p in sorted((d / "outputs").glob("events-*.jsonl")):
            with p.open("rb") as f:
                for line in f:
                    try:
                        event = json.loads(line)
                        # Early D256 tie diagnostics used "rank" for an array of
                        # scores. Preserve the raw JSON and leave process ID unknown.
                        rank = event["rank"]
                        if event["phase"] == "rank" and isinstance(rank, list):
                            rank = None
                        db.execute("INSERT INTO events VALUES (?,?,?,?,?,?,?)", (
                            d.name, event["at"], event["phase"], rank,
                            event.get("epoch"), event.get("step"), line.decode()))
                    except (ValueError, KeyError, TypeError):
                        if end.get("status") == "completed":
                            raise
                        print(f"partial event preserved in {p}", file=sys.stderr)
    db.commit()


def main():
    os.chdir(ROOT)
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run")
    run.add_argument("--plan", required=True)
    run.add_argument("--sync", action="store_true", help="push registration and final record to origin")
    run.add_argument("--parent")
    run.add_argument("argv", nargs=argparse.REMAINDER)
    note = sub.add_parser("note")
    note.add_argument("id")
    note.add_argument("outcome", choices=OUTCOMES)
    note.add_argument("text")
    fix = sub.add_parser("recover")
    fix.add_argument("id")
    fix.add_argument("why")
    check = sub.add_parser("verify")
    check.add_argument("--base")
    query = sub.add_parser("query")
    query.add_argument("sql", nargs="?", default="SELECT id,kind,status,rc,outcome,question FROM runs ORDER BY started")
    sub.add_parser("index")
    sub.add_parser("sync", help="check and push the current branch to origin, then confirm its SHA")
    args = cli.parse_args()
    if args.action in ("query", "index"):
        if args.action == "index":
            verify()
            target = gitdir() / "experiments.sqlite"
            tmp = target.with_name(new_id() + ".sqlite")
            with contextlib.closing(sqlite3.connect(tmp)) as db:
                index(db)
            os.replace(tmp, target)
            print(target)
        else:
            with contextlib.closing(sqlite3.connect(":memory:")) as db:
                index(db)
                db.execute("PRAGMA query_only = ON")
                cur = db.execute(args.sql)
                print("\t".join(f[0] for f in cur.description))
                for r in cur:
                    print("\t".join(str(v) for v in r))
        return 0
    with locked() as lockfd:
        if args.action == "run":
            return launch(args, lockfd)
        if args.action == "verify":
            verify(args.base)
            print("verified", len(list(RUNS.glob("*"))), "runs")
        elif args.action == "sync":
            sync()
        elif args.action == "recover":
            recover(existing(args.id), args.why)
        else:
            review(existing(args.id), args.outcome, args.text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
