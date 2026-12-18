#!/usr/bin/env python3
"""Re-record the hash of every plan block (the text between <!-- plan:start --> and <!-- plan:end -->).

Run this only after you changed a plan block on purpose: `make plan-lock`.
"""
import hashlib, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))
lock = {}
for w in man['weeks']:
    for d in w['days']:
        p = w['dir'] + '/' + d['file']
        t = open(os.path.join(ROOT, p), encoding='utf8').read()
        m = re.search(r'<!-- plan:start -->\n(.*?)\n<!-- plan:end -->', t, flags=re.S)
        lock[p] = hashlib.sha256(m.group(1).encode()).hexdigest()
json.dump(lock, open(os.path.join(ROOT, 'scripts', 'plan_blocks.json'), 'w'), indent=1)
print('locked %d plan blocks' % len(lock))
