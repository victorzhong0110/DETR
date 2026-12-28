"""Instrumentation for the reference DETR training and evaluation loop."""
import datetime
import json
import math
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
RANK = 0
EPOCH = None
PART = 0


def active():
    p = os.environ.get("DETR_RUN")
    if not p:
        raise RuntimeError("Use python ledger.py run --plan PLAN.json -- python main.py ...")
    d = Path(p).resolve()
    if (d.parent != ROOT / "experiments" / "runs" or not (d / "start.json").is_file()
            or (d / "end.json").exists()):
        raise RuntimeError("No open experiment registration")
    return d


def prepare(args):
    d = active()
    plan = json.loads((d / "plan.json").read_bytes())
    if args.output_dir:
        raise ValueError("ledger assigns a fresh output directory; omit --output_dir")
    if args.seed != plan["seed"]:
        raise ValueError("seed does not match plan")
    if not args.coco_path:
        raise ValueError("supply --coco_path and list it in inputs")
    declared = {Path(p).resolve() for p in plan["inputs"].values()}
    for path in (args.coco_path, args.coco_panoptic_path, args.resume, args.frozen_weights):
        if path and (path.startswith(("http:", "https:")) or Path(path).resolve() not in declared):
            raise ValueError(f"declare this local input in the plan: {path}")
    if args.resume:
        start = json.loads((d / "start.json").read_bytes())
        if not start["parent"] and not plan.get("external_weights"):
            raise ValueError("continuations require --parent; for external pretrained weights declare the source in the plan and set external_weights=true")
    if not subprocess.run(["git", "config", "--get", "filter.lfs.process"], stdout=subprocess.PIPE).stdout.strip():
        raise RuntimeError("Install Git LFS before training")
    subprocess.run(["git", "lfs", "version"], check=True)
    args.output_dir = str(d / "outputs")


def native(value):
    if isinstance(value, dict):
        return {str(k): native(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [native(v) for v in value]
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, float) and not math.isfinite(value):
        return str(value)
    if hasattr(value, "tolist"):
        return native(value.tolist())
    return value


def emit(phase, **payload):
    global PART
    if not os.environ.get("DETR_RUN"):
        return  # upstream module tests outside the executable
    out = active() / "outputs"
    def name():
        return out / f"events-{RANK:04}-{PART:06}.jsonl"
    if name().exists() and name().stat().st_size >= 8 * 1024 * 1024:
        PART += 1
    row = {"at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "phase": phase, "rank": RANK, "epoch": EPOCH, **payload}
    with name().open("ab") as log:
        log.write((json.dumps(native(row), ensure_ascii=False, allow_nan=False) + "\n").encode())


def targets(batch):
    return [{k: t[k] for k in ("image_id", "size", "orig_size", "boxes", "labels") if k in t}
            for t in batch]
