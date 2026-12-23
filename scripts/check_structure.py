#!/usr/bin/env python3
"""Structural checks for the roadmap source. Exit status 1 if any check fails.

Each week is read as its index.md plus the plan block of each day page (the roadmap view of the
week). Lesson content is checked by check_lessons.py.

Checks: 17 weeks, required sections, six days per week with Watch/Task/Check/Keep,
resource IDs used in a day resolve to a table row, unique IDs, table shape, LaTeX
delimiters, and that docs/ + weeks/ assemble into the single Markdown file the exports use.
"""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
errors, warnings = [], []
TOKEN = r'W\d\d[VREA]\d+(?:-[VREA]?\d+)?'
def expand(tok):
    m = re.match(r'(W\d\d)([VREA])(\d+)(?:-([VREA])?(\d+))?$', tok)
    a = int(m.group(3)); b = int(m.group(5)) if m.group(5) else a
    return ['%s%s%d' % (m.group(1), m.group(2), k) for k in range(a, b + 1)]
def err(m): errors.append(m)

man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))
import assemble
WEEKS = {}
for w in man['weeks']:
    idx = assemble.strip_site(assemble.read(w['dir'] + '/' + w['index'])).rstrip('\n')
    parts = [idx]
    for d in w['days']:
        parts.append('### Day %d %s' % (d['n'], d['title']))
        parts.append(assemble.plan_block(assemble.read(w['dir'] + '/' + d['file']), d['file']))
    WEEKS[w['dir']] = '\n\n'.join(parts)
files = sorted(WEEKS)
if len(files) != 17: err('expected 17 weeks, found %d' % len(files))
all_ids = {}
SECTIONS = ['Why this week matters', 'Overall purpose', 'Connecting the mathematics to examples', 'Resources',
            'Alternative video sources (not YouTube)']
for f in files:
    name = os.path.basename(f)
    t = WEEKS[f]
    lines = t.split('\n')
    m = re.match(r'^# Week (\d+)\. ', lines[0])
    if not m: err('%s: first line is not "# Week N."' % name); continue
    n = int(m.group(1))
    if not name.startswith('week-%02d-' % n): err('%s: file name does not match week number %d' % (name, n))
    heads = [l[3:] for l in lines if l.startswith('## ')]
    for s in SECTIONS:
        if s not in heads: err('%s: missing section "%s"' % (name, s))
    for s in ('**Solved practice', '**Known gaps.**', '**Scope and fit:**'):
        if s not in t: err('%s: missing %s' % (name, s))
    days = re.findall(r'^### Day (\d) ', t, re.M)
    if days != [str(i) for i in range(1, 7)]: err('%s: days found %s' % (name, days))
    # day blocks
    parts = re.split(r'^### Day (\d) ', t, flags=re.M)
    for i in range(1, len(parts), 2):
        d, body = int(parts[i]), parts[i + 1]
        need = ['**Watch:**', '**Task', '**Check', '**Keep'] if d <= 5 else ['**Check', '**Keep']
        for k in need:
            if k not in body: err('%s Day %d: missing %s' % (name, d, k))
    # IDs defined in tables of this week
    ids = []
    for l in lines:
        mm = re.match(r'^\| (W\d\d[VREA]\d+(?:-[VREA]?\d+)?) \|', l)
        if mm:
            ids.extend(expand(mm.group(1)))
            if len(re.split(r'(?<!\\)\|', l)) != 7: err('%s: table row %s does not have 5 cells' % (name, mm.group(1)))
    if len(ids) != len(set(ids)): err('%s: duplicate resource IDs' % name)
    for i in ids:
        if not i.startswith('W%02d' % n): err('%s: ID %s is in the wrong week' % (name, i))
        all_ids[i] = n
    # LaTeX delimiters
    for ln, l in enumerate(lines, 1):
        if '\\(' in l or '\\[' in l: err('%s:%d uses \\( or \\[ (use $...$ only)' % (name, ln))
        s = l.replace('\\$', '')
        if s.count('$') % 2 and not s.startswith('$$'): err('%s:%d odd number of $' % (name, ln))
for f in files:
    t = WEEKS[f]
    for m in re.finditer(r'\*\*Watch:\*\*([^\n]*)', t):
        for i in [x for tok in re.findall(TOKEN, m.group(1)) for x in expand(tok)]:
            if i not in all_ids: err('%s: Watch line cites %s, which has no table row' % (os.path.basename(f), i))
    for m in re.finditer(r'\*\*Read:\*\*([^\n.]*)', t):
        for i in [x for tok in re.findall(TOKEN, m.group(1)) for x in expand(tok)]:
            if i not in all_ids: err('%s: Read line cites %s, which has no table row' % (os.path.basename(f), i))
# manifest / assembly
for d in man['docs']:
    if not os.path.exists(os.path.join(ROOT, d['file'])): err('missing doc ' + d['file'])
try:
    out = assemble.assemble()
    if out.count('\n##### Day ') != 102: err('assembled file has %d Day headings, expected 102' % out.count('\n##### Day '))
except Exception as e:
    err('assembly failed: %r' % e)
n_alt = sum(1 for i in all_ids if i[3] == 'A')
print('weeks: %d   resource rows: %d   alternative-video rows: %d' % (len(files), len(all_ids), n_alt))
if errors:
    print('\n%d problem(s):' % len(errors))
    for e in errors[:60]: print(' -', e)
    sys.exit(1)
print('structure OK')
