#!/usr/bin/env python3
"""Run every scripts/verify/wNN.py and report. Exit status 1 if any fails, or is missing for a complete week."""
import glob, json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
man = json.load(open(os.path.join(here, '..', 'manifest.json'), encoding='utf8'))
complete = {w['n'] for w in man['weeks'] if w.get('lessons')}
bad = 0
for n in range(1, 17):
    p = os.path.join(here, 'w%02d.py' % n)
    if not os.path.exists(p):
        if n in complete:
            print('week %02d: no verification script' % n); bad += 1
        continue
    r = subprocess.run([sys.executable, p], capture_output=True, text=True, cwd=here, timeout=600)
    print((r.stdout + r.stderr).strip())
    bad += r.returncode != 0
print('verification: %s' % ('all weeks passed' if not bad else '%d week(s) failed or missing' % bad))
sys.exit(1 if bad else 0)
