#!/usr/bin/env python3
"""Run every lesson example locally and report PASS / FAIL.

    pip install -r requirements.txt
    python run_all.py            # all lessons
    python run_all.py 21 48      # only lessons 21 and 48
"""
import ast, asyncio, glob, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER = "import ast,asyncio,sys;c=compile(open(sys.argv[1]).read(),sys.argv[1],'exec',flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT);r=eval(c,{'__name__':'__main__'});asyncio.run(r) if asyncio.iscoroutine(r) else None"

want = set(sys.argv[1:])
files = sorted(f for f in glob.glob(os.path.join(HERE, "0*_*", "[0-9][0-9]_*.py")) if "_real_library" not in f)
failed = 0
for f in files:
    n = os.path.basename(f)[:2]
    if want and str(int(n)) not in want and n not in want:
        continue
    r = subprocess.run([sys.executable, "-c", RUNNER, f], capture_output=True, text=True, timeout=300)
    ok = r.returncode == 0
    failed += not ok
    print(("PASS " if ok else "FAIL ") + os.path.relpath(f, HERE))
    if not ok:
        print("     " + (r.stderr.strip().splitlines() or ["?"])[-1])
print("\n%d lessons, %d failed" % (len(files) if not want else len(want), failed))
sys.exit(1 if failed else 0)
