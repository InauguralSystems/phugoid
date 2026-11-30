#!/usr/bin/env python3
"""Untimed histories from the actual C6 loops; no hooks enter timed files."""
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent.parent
N = 120000


def check(source, mode, exe):
    for arm in ("write", "floor"):
        needle = f'    print of f"{arm} {{i}}"\n'
        assert source.count(needle) == 1, "source-boundary." + arm
        hook = "".join(f'    print of ("CHANNEL {name} " + (json_encode of (trajectory of {name})))\n'
                       for name in ("u", "w", "q", "th", "i"))
        source = source.replace(needle, hook + needle)
    with tempfile.TemporaryDirectory(prefix="phugoid-ap-work-") as td:
        p = Path(td) / "work.eigs"
        p.write_text(source)
        result = subprocess.run([exe, str(p), mode], capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, ("execution", result.stderr)
    lines = result.stdout.splitlines()
    assert lines[-1] == f"{mode} {N}" and len(lines) == 6, "population." + mode
    state = {}
    for line in lines[:-1]:
        tag, name, payload = line.split(" ", 2)
        assert tag == "CHANNEL" and name not in state, "population.channels"
        t = json.loads(payload)
        assert t["numeric"] and len(t["values"]) == 11 and len(t["raw"]) == 10, mode + "." + name
        assert t["entropy"] is None and t["last_entropy"] is None and t["dh"] == [], mode + ".numeric-channel"
        functions = {"u": lambda i: 280 + math.sin(i * .01),
                     "w": lambda i: 2 + math.cos(i * .01),
                     "q": lambda i: .01 * math.sin(i * .03),
                     "th": lambda i: .02 * math.cos(i * .02),
                     "i": lambda i: i + 1}
        want = [functions[name](i) for i in range(N - 11, N)]
        assert all(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
                   for a, b in zip(t["values"], want)), mode + "." + name
        state[name] = {k: t[k] for k in ("values", "rel", "raw", "exact", "best", "since")}
    assert set(state) == {"u", "w", "q", "th", "i"}, "population.channels"
    return state


def main():
    exe = shutil.which(os.environ.get("EIGENSCRIPT", "eigenscript"))
    assert exe, "runtime.executable"
    source = (ROOT / "tests/ap_profile.eigs").read_text()
    states = [check(source, arm, exe) for arm in ("write", "floor")]
    assert states[0] == states[1], "semantic.observed-unobserved-numeric-history"
    print("PASS: C6 actual write/floor retain identical numeric signals on all five bindings")
    for arm in ("write", "floor"):
        start = source.index("define run_" + arm + "(")
        stop = source.find("\ndefine ", start + 1)
        if stop < 0:
            stop = len(source)
        body = source[start:stop]
        needle = "q is 0.01 * (sin of (i * 0.03))"
        assert body.count(needle) == 1, "plant.applied." + arm
        mutant = source[:start] + body.replace(needle, "q is q") + source[stop:]
        try:
            check(mutant, arm, exe)
        except AssertionError as e:
            assert str(e) == arm + ".q", ("plant.named-red", str(e))
        else:
            raise AssertionError("plant.missing-write-not-rejected." + arm)
        print("PASS: C6 actual missing-q-write plant rejected in " + arm)


if __name__ == "__main__":
    try:
        main()
    except (AssertionError, OSError, ValueError, subprocess.TimeoutExpired) as e:
        raise SystemExit("FAIL C6 stored-work: " + str(e))
