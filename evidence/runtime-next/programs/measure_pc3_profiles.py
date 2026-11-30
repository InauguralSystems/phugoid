#!/usr/bin/env python3
"""Fixed seven-pair profile census, counterbalanced AB/BA, serial only.

Run from the repository root. Retains raw nanoseconds, outputs, runtime
hashes, paired medians/IQRs and A/A controls. No thresholds are selected here.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import statistics
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[3]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("kind", choices=("ap", "swarm"))
parser.add_argument("--old", required=True)
parser.add_argument("--new", required=True)
parser.add_argument("--out", required=True)
args = parser.parse_args()
out = Path(args.out)
assert not out.exists(), "refuse to replace a measurement"
assert os.getloadavg()[0] < 1.5, "quiet preflight requires load1 < 1.5"
env = {k: v for k, v in os.environ.items() if not k.startswith("EIGS_")}
data = {"kind": args.kind, "pairs_per_row": 7, "load_before": os.getloadavg(),
        "clock": "monotonic_ns; process wall; no shell witness parsing in interval",
        "order": "AB on even pairs, BA on odd; old/new reversed on odd pairs",
        "runtime": {}, "rows": {}, "runs": []}
for label in ("old", "new"):
    binary = str(Path(getattr(args, label)).resolve())
    symbols = subprocess.run(["nm", "-D", binary], capture_output=True, text=True, check=True)
    assert "__asan" not in symbols.stdout and "__ubsan" not in symbols.stdout
    data["runtime"][label] = {"path": binary,
                              "sha256": hashlib.file_digest(open(binary, "rb"), "sha256").hexdigest()}


def run(label, arm, n=0, force=False, driver=None):
    binary = data["runtime"][label]["path"]
    if args.kind == "ap":
        cmd = [binary, "tests/ap_profile_noread.eigs"] if arm == "noread" else [binary, "tests/ap_profile.eigs", arm]
        expected = f"{arm} 120000" if arm != "read" else "read 76552 480000"
    else:
        cmd = [binary, "tests/swarm_profile_unarmed.eigs", str(n)] if arm == "unarmed" else [binary, driver or "tests/swarm_profile.eigs", arm, str(n)]
        frames = 1 if driver else 1500
        digest = 279212764 if driver else {1: 279590118, 4: 1119436234, 16: 4466955440}[n]
        hits = {1: 0, 4: 5974, 16: 21126}[n] if arm in ("ceiling", "disciplined") else 0
        evals = n * frames if arm in ("ceiling", "disciplined") else 0
        expected = f"{arm} {n} {frames} {hits} {digest} {n * frames} {evals}\nprofiled {arm} n={n} digest={digest}"
    t0 = time.monotonic_ns()
    p = subprocess.run(cmd, cwd=ROOT, env=dict(env, **({"EIGS_OBS_FORCE": "1"} if force else {})), capture_output=True, text=True, timeout=180)
    t1 = time.monotonic_ns()
    assert p.returncode == 0 and p.stdout.strip() == expected, (cmd, p.returncode, p.stdout, p.stderr)
    data["runs"].append({"runtime": label, "arm": arm, "n": n, "force": force,
                         "start_ns": t0, "end_ns": t1, "stdout": p.stdout, "rc": p.returncode})
    return (t1 - t0) / 1e9


def pair(label, a, b, i, n=0, force=False, overhead=0):
    if i % 2:
        tb, ta = run(label, b, n, force), run(label, a, n, force)
    else:
        ta, tb = run(label, a, n, force), run(label, b, n, force)
    assert ta > overhead and tb > overhead
    key = f"{label}:{a}/{b}:N{n}:force{int(force)}"
    data["rows"].setdefault(key, []).append({"a_s": ta, "b_s": tb, "ratio": (ta - overhead) / (tb - overhead)})
    out.write_text(json.dumps(data, indent=2) + "\n")


if args.kind == "ap":
    for i in range(7):
        for label in (("old", "new") if i % 2 == 0 else ("new", "old")):
            for a, b, force in (("read", "write", False), ("write", "floor", False),
                                ("write", "noread", False), ("write", "noread", True),
                                ("write", "write", False)):
                pair(label, a, b, i, force=force)
else:
    with tempfile.TemporaryDirectory(prefix=".pc3-overhead-", dir=ROOT) as td:
        driver = Path(td) / "driver.eigs"
        source = (ROOT / "tests/swarm_profile.eigs").read_text()
        assert source.count("FRAMES is 1500\n") == 1
        driver.write_text(source.replace("FRAMES is 1500\n", "FRAMES is 1\n"))
        overheads = [run("new", "floor", 1, driver=str(driver)) for _ in range(5)]
    data["overhead_s"] = overheads
    for i in range(7):
        for n in (1, 4, 16):
            for a in ("ceiling", "disciplined", "unarmed"):
                pair("new", a, "floor", i, n=n, overhead=min(overheads))
        pair("new", "floor", "floor", i, n=16, overhead=min(overheads))
data["summary"] = {}
for key, pairs in data["rows"].items():
    ratios = [p["ratio"] for p in pairs]
    q1, _, q3 = statistics.quantiles(ratios, n=4, method="inclusive")
    data["summary"][key] = {"median": statistics.median(ratios), "q1": q1, "q3": q3,
                            "iqr": q3 - q1, "min": min(ratios), "max": max(ratios)}
data["complete"] = True
out.write_text(json.dumps(data, indent=2) + "\n")
print(json.dumps(data["summary"], indent=2))
