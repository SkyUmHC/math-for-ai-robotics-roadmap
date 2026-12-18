#!/usr/bin/env python3
"""Assemble the roadmap into one Markdown file (the input of the PDF and Word build).

The roadmap edition contains the guide pages, each week's overview, and the plan block of each
day (the text between <!-- plan:start --> and <!-- plan:end -->). The lesson notes, teacher
notes and figures around the plan block are not part of it, and neither is any text between
<!-- site:start --> and <!-- site:end -->.

Usage: python3 scripts/assemble.py [output.md]
"""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))

def read(path):
    return open(os.path.join(ROOT, path), encoding='utf8').read()

def unshift(t, d):
    out = []
    for l in t.split('\n'):
        m = re.match(r'^(#{1,6}) (.*)$', l)
        if m:
            l = '#' * (len(m.group(1)) + d) + ' ' + m.group(2)
        out.append(l)
    return '\n'.join(out)

def strip_site(t):
    return re.sub(r'<!-- site:start -->.*?<!-- site:end -->\n*', '', t, flags=re.S)

def plan_block(t, where):
    m = re.search(r'<!-- plan:start -->\n(.*?)\n<!-- plan:end -->', t, flags=re.S)
    if not m:
        raise SystemExit('no plan block in ' + where)
    return m.group(1).strip('\n')

def assemble():
    parts = []
    for d in man['docs']:
        t = read(d['file']).rstrip('\n')
        if d['h1']:
            first = '# %s\n\n' % d['h1']
            assert t.startswith(first), d['file']
            t = t[len(first):]
        t = unshift(t, d['shift'])
        if d['anchor0']:
            t = '<a id="%s"></a>\n\n' % d['anchor0'] + t
        parts.append(t)
    parts.append(man['glue'])
    for w in man['weeks']:
        pieces = [unshift(strip_site(read(w['dir'] + '/' + w['index'])).rstrip('\n'), w['shift'])]
        byn = {d['n']: d for d in w['days']}
        for g in w['groups']:
            pieces.append('#### ' + g['heading'])
            if g.get('intro'):
                pieces.append(read(w['dir'] + '/' + g['intro']).strip('\n'))
            for n in g['days']:
                d = byn[n]
                pieces.append('##### Day %d %s' % (n, d['title']))
                pieces.append(plan_block(read(w['dir'] + '/' + d['file']), d['file']))
        t = '\n\n'.join(pieces)
        # week index keeps its own heading level; the group and day headings sit one and two levels lower
        parts.append(t)
    out = '\n\n'.join(parts)
    return out + ('\n' if man['trailing_newline'] else '')

if __name__ == '__main__':
    out = assemble()
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w', encoding='utf8').write(out)
    else:
        sys.stdout.write(out)
