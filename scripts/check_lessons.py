#!/usr/bin/env python3
"""Check the lesson pages and teaching guides against the authoring guide.

Usage: python3 scripts/check_lessons.py [--week N] [--no-run]

Weeks whose manifest entry has "lessons": false are still being written: for those only the
locked plan blocks are checked. Set "lessons": true when a week's lessons are complete.

For each selected week it checks every day page and the week's teaching guide, and runs every
```python block in a separate process. Exit status 1 on any error.
"""
import hashlib, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))
lock = json.load(open(os.path.join(ROOT, 'scripts', 'plan_blocks.json'), encoding='utf8'))
argv = sys.argv[1:]
only = int(argv[argv.index('--week') + 1]) if '--week' in argv else None
RUN = '--no-run' not in argv

DAY = ['Study notes', "Today's work", 'Practice with solutions', 'Common mistakes', 'Why it matters',
       'Self-test', "Teacher's notes", 'Go further']
DAY6 = ['The week on one page', "Today's work", 'Marking scheme and worked solutions', 'Repair paths',
        'Bridge problem', 'Cumulative review', 'Reflection', "Teacher's notes"]
GUIDE = ['The week at a glance', 'Learning outcomes', 'Before the week: prerequisite check',
         'Day-by-day teaching plan', 'Misconceptions and how to meet them', 'Pacing for slow and fast classes',
         'Questions for discussion and oral checks', 'Assessment', 'Materials', 'Resources to preview']
errors, warns = [], []

def words(t):
    t = re.sub(r'```.*?```', ' ', t, flags=re.S)
    t = re.sub(r'\$\$.*?\$\$', ' M ', t, flags=re.S)
    t = re.sub(r'\$[^$\n]*\$', ' M ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(re.findall(r"[A-Za-z][A-Za-z'’-]*", t))

def sections(t):
    """Split a page into {heading: text} for '## ' headings (text excludes the heading line)."""
    parts = re.split(r'^## (.*)$', t, flags=re.M)
    return parts[0], [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]

def common(path, t, new_text):
    rel = os.path.relpath(path, ROOT)
    def err(m): errors.append('%s: %s' % (rel, m))
    for ln, l in enumerate(new_text.split('\n'), 1):
        if '\\(' in l or '\\[' in l: err('line uses \\( or \\[ (use $...$ only)')
        if l.startswith('```') or l.startswith('    '): continue
        s = l.replace('\\$', '')
        if s.count('$') % 2 and s.strip() not in ('$$',) and not s.startswith('$$'):
            err('odd number of $ in: ' + l[:70])
        if l.startswith('|') and any('|' in m for m in re.findall(r'\$([^$]*)\$', l.replace('\\$', ''))):
            err('| or \\| inside math in a table row (use \\lvert, \\rvert, \\Vert): ' + l[:60])
        if '—' in l: err('em dash (use a comma, colon or full stop): ' + l[:60])
        if re.search(r'https?://', l): err('web address in new material (cite resource IDs instead): ' + l[:60])
        if re.search('[\U0001F300-\U0001FAFF\u2600-\u27BF]', l): err('emoji or pictograph: ' + l[:50])
    for block in re.findall(r'<details[^>]*>(.*?)</details>', t, flags=re.S):
        block = re.sub(r'```.*?```', ' ', block, flags=re.S)
        for m in re.finditer(r'<(?!(?:/?(?:summary|details|br|a|sup|sub|em|strong|b|i)\b|!--))(?=[A-Za-z/!])', block):
            err('"<" directly before a letter inside a hidden block is read as an HTML tag (write "a < b"): ' + block[max(0, m.start() - 20):m.start() + 20].replace('\n', ' '))
    for m in re.finditer(r'!\[[^\]]*\]\(([^)]+)\)', t):
        img = os.path.normpath(os.path.join(os.path.dirname(path), m.group(1)))
        if not os.path.exists(img): err('image not found: ' + m.group(1))
    for m in re.finditer(r'!\[([^\]]*)\]\(', t):
        if len(m.group(1)) < 15: err('image alt text too short (describe the figure): "%s"' % m.group(1))
    if RUN:
        for k, m in enumerate(re.finditer(r'```python\n(.*?)```', new_text, flags=re.S), 1):
            try:
                r = subprocess.run([sys.executable, '-c', m.group(1)], capture_output=True, text=True, timeout=60, cwd='/tmp')
                if r.returncode: err('python block %d failed: %s' % (k, r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ''))
            except subprocess.TimeoutExpired:
                err('python block %d timed out' % k)

def check_day(w, d):
    path = os.path.join(ROOT, w['dir'], d['file'])
    rel = os.path.relpath(path, ROOT)
    t = open(path, encoding='utf8').read()
    def err(m): errors.append('%s: %s' % (rel, m))
    n = d['n']
    if not t.startswith('# Day %d: %s\n' % (n, d['title'])): err('first line must be "# Day %d: %s"' % (n, d['title']))
    m = re.search(r'<!-- plan:start -->\n(.*?)\n<!-- plan:end -->', t, flags=re.S)
    if not m: err('plan block markers missing'); return 0
    if hashlib.sha256(m.group(1).encode()).hexdigest() != lock.get(os.path.relpath(path, ROOT).replace(os.sep, '/')):
        err('the plan block between the markers was changed (it is locked; report an error in it instead)')
    new_text = t[:m.start()] + t[m.end():]
    common(path, t, new_text)
    head, secs = sections(t)
    names = [s[0] for s in secs]
    want = DAY6 if n == 6 else DAY
    if names != want: err('## headings are %s, expected %s' % (names, want)); return 0
    body = dict(secs)
    if n == 6:
        if not re.search(r'^\*\*Purpose\.\*\*', head, flags=re.M): err('missing **Purpose.** line')
        if not re.search(r'^\*\*Rules\.\*\*', head, flags=re.M): err('missing **Rules.** line')
        if not re.search(r'^\*\*You need\.\*\*', head, flags=re.M): err('missing **You need.** line')
        if len(re.findall(r'<summary>', body['Marking scheme and worked solutions'])) < 3: err('Marking scheme needs a worked solution for each checkpoint part')
        if len(re.findall(r'^\|', body['Repair paths'], flags=re.M)) < 4: err('Repair paths needs a table (header, rule and at least two rows)')
        if '<summary>' not in body['Bridge problem']: err('Bridge problem needs a hidden full solution')
        if len(re.findall(r'<summary>', body['Cumulative review'])) < 4: err('Cumulative review needs at least 4 questions with hidden solutions')
        if words(body["The week on one page"]) < 250: err('The week on one page is under 250 words')
    else:
        for tag in ("**Today's question.**", '**By the end of today you can:**', '**You need.**'):
            if tag not in head: err('missing ' + tag)
        nw = words(body['Study notes'])
        if nw < 600: err('Study notes has %d prose words (formulas not counted); at least 600 required' % nw)
        if nw > 2600: warns.append('%s: Study notes has %d prose words (long)' % (rel, nw))
        notes = body['Study notes']
        if not re.search(r'^> \*\*Definition %d\.\d+' % w['n'], notes, flags=re.M):
            err('Study notes need at least one numbered definition block ("> **Definition %d.k (name).**")' % w['n'])
        if not re.search(r'^> \*\*(Theorem|Proposition|Lemma|Corollary) %d\.\d+' % w['n'], notes, flags=re.M):
            err('Study notes need at least one numbered result block ("> **Theorem %d.k (name).**")' % w['n'])
        if len(re.findall(r'<summary>Solution', body['Practice with solutions'])) < 5: err('Practice needs at least 5 problems, each with <summary>Solution</summary>')
        if len(re.findall(r'^\s*[-*] ', body['Common mistakes'], flags=re.M)) < 3: err('Common mistakes needs at least 3 bullets')
        if not 40 <= words(body['Why it matters']) <= 220: err('Why it matters must be 40 to 220 words')
        if len(re.findall(r'^\d+\. ', body['Self-test'], flags=re.M)) < 5: err('Self-test needs at least 5 numbered questions')
        if '<summary>Answers' not in body['Self-test']: err('Self-test needs a hidden <summary>Answers</summary> block')
        if len(re.findall(r'^\s*[-*] ', body['Go further'], flags=re.M)) < 2: err('Go further needs at least 2 bullets')
        if '<details' not in body["Teacher's notes"]: err("Teacher's notes must sit inside <details markdown=\"1\">")
        if words(body["Teacher's notes"]) < 120: err("Teacher's notes under 120 words")
    for tag in re.findall(r'<details[^>]*>', t):
        if 'markdown="1"' not in tag: err('<details> without markdown="1": ' + tag)
    return len(re.findall(r'!\[', t))

def check_guide(w):
    path = os.path.join(ROOT, w['dir'], 'teaching-guide.md')
    rel = os.path.relpath(path, ROOT)
    def err(m): errors.append('%s: %s' % (rel, m))
    if not os.path.exists(path): err('missing'); return
    t = open(path, encoding='utf8').read()
    if not t.startswith('# Week %d teaching guide' % w['n']): err('first line must start "# Week %d teaching guide"' % w['n'])
    common(path, t, t)
    head, secs = sections(t)
    names = [s[0] for s in secs]
    if names != GUIDE: err('## headings are %s, expected %s' % (names, GUIDE)); return
    body = dict(secs)
    plan = body['Day-by-day teaching plan']
    for n in range(1, 7):
        if not re.search(r'^### Day %d\b' % n, plan, flags=re.M): err('Day-by-day teaching plan lacks "### Day %d"' % n)
    if len(re.findall(r'^\d+\. ', body['Before the week: prerequisite check'], flags=re.M)) < 5: err('prerequisite check needs at least 5 numbered questions')
    if '<summary>' not in body['Before the week: prerequisite check']: err('prerequisite check needs hidden answers')
    if len(re.findall(r'^\|', body['Misconceptions and how to meet them'], flags=re.M)) < 5: err('Misconceptions needs a table with at least 3 rows')
    nw = words(t)
    if nw < 1500: err('only %d words; at least 1500 required' % nw)

total_figs = 0
def check_plan_only(w):
    for d in w['days']:
        p = w['dir'] + '/' + d['file']
        t = open(os.path.join(ROOT, p), encoding='utf8').read()
        m = re.search(r'<!-- plan:start -->\n(.*?)\n<!-- plan:end -->', t, flags=re.S)
        if not m: errors.append(p + ': no plan block'); continue
        if hashlib.sha256(m.group(1).encode()).hexdigest() != lock.get(p):
            errors.append(p + ': plan block changed (run make plan-lock only if the change is deliberate)')

REF = ['Notation', 'Definitions', 'Results', 'Formulas and identities', 'Common pitfalls']
LAB = ['Setup', 'Exercises', 'What the lab shows']

def check_extra(w, fname, title, want, min_words):
    path = os.path.join(ROOT, w['dir'], fname)
    rel = os.path.relpath(path, ROOT)
    def err(m): errors.append('%s: %s' % (rel, m))
    if not os.path.exists(path): err('missing'); return
    t = open(path, encoding='utf8').read()
    if not t.startswith('# Week %d %s' % (w['n'], title)): err('first line must start "# Week %d %s"' % (w['n'], title))
    common(path, t, t)
    head, secs = sections(t)
    if [x[0] for x in secs] != want: err('## headings are %s, expected %s' % ([x[0] for x in secs], want))
    if words(t) < min_words: err('only %d words; at least %d required' % (words(t), min_words))
    if fname == 'lab.md':
        body = dict(secs).get('Exercises', '')
        labs = re.findall(r'^### Lab \d+', body, flags=re.M)
        if len(labs) < 4: err('Exercises needs at least 4 "### Lab k" items')
        if len(re.findall(r'```python', body)) < len(labs): err('every lab item needs a python block')
        if len(re.findall(r'<summary>Expected output', body)) < len(labs): err('every lab item needs <summary>Expected output</summary>')

done_weeks = 0
for w in man['weeks']:
    if only and w['n'] != only: continue
    if not w.get('lessons'):
        check_plan_only(w); continue
    done_weeks += 1
    figs = 0
    for d in w['days']:
        figs += check_day(w, d) or 0
    check_guide(w)
    check_extra(w, 'reference.md', 'reference sheet', REF, 900)
    check_extra(w, 'lab.md', 'computational lab', LAB, 700)
    if figs < 4: errors.append('week %d: %d figures referenced; at least 4 required' % (w['n'], figs))
    vp = os.path.join(ROOT, 'scripts', 'verify', 'w%02d.py' % w['n'])
    if not os.path.exists(vp): errors.append('week %d: scripts/verify/w%02d.py is missing' % (w['n'], w['n']))
    fp = os.path.join(ROOT, 'scripts', 'figures', 'w%02d.py' % w['n'])
    if not os.path.exists(fp): errors.append('week %d: scripts/figures/w%02d.py is missing' % (w['n'], w['n']))
    total_figs += figs
for x in warns: print('warning:', x)
if errors:
    print('%d problem(s):' % len(errors))
    for e in errors[:80]: print(' -', e)
    if len(errors) > 80: print(' ... and %d more' % (len(errors) - 80))
    sys.exit(1)
print('lessons OK: %d complete week(s), %d figures referenced' % (done_weeks, total_figs))
