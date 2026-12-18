#!/usr/bin/env python3
"""Write the "Lessons this week" table into the index.md of every week whose lessons are complete.

The table sits between <!-- site:start --> and <!-- site:end -->, so the roadmap export leaves it out.
Run again after a week is marked "lessons": true in scripts/manifest.json; the block is replaced, not repeated.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))
BLOCK = re.compile(r'<!-- site:start -->.*?<!-- site:end -->\n\n', flags=re.S)

def table(w):
    rows = ['<!-- site:start -->', '**Lessons this week**', '',
            '| Day | Lesson | Kind |', '|:---:|---|---|']
    for d in w['days']:
        kind = 'Closed-notes checkpoint' if d['n'] == 6 else 'Lesson'
        rows.append('| %d | [%s](%s) | %s |' % (d['n'], d['title'], d['file'], kind))
    rows += ['', 'Also this week: the [reference sheet](reference.md) (notation, definitions, results and formulas on one page) '
             'and the [computational lab](lab.md) (numerical experiments with checked output).']
    rows += ['', 'For the teacher: [Week %d teaching guide](teaching-guide.md), with the session plans, '
             'misconceptions, pacing and how to mark the checkpoint.' % w['n'], '<!-- site:end -->', '', '']
    return '\n'.join(rows)

for w in man['weeks']:
    p = os.path.join(ROOT, w['dir'], w['index'])
    t = BLOCK.sub('', open(p, encoding='utf8').read())
    if w.get('lessons'):
        head, rest = t.split('\n\n', 1)            # '# Week N. Title'
        intro, rest = rest.split('\n\n', 1)        # the hours / load line
        t = head + '\n\n' + intro + '\n\n' + table(w) + rest
    open(p, 'w', encoding='utf8').write(t)
    print('week %02d: %s' % (w['n'], 'table written' if w.get('lessons') else 'no table'))
