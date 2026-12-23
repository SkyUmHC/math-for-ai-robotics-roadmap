#!/usr/bin/env python3
"""Regenerate every figure: runs scripts/figures/wNN.py for each week that has one."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
for n in range(1, 17):
    p = os.path.join(here, 'w%02d.py' % n)
    if os.path.exists(p):
        subprocess.run([sys.executable, p], check=True, cwd=here)
        print('week %02d figures written' % n)
