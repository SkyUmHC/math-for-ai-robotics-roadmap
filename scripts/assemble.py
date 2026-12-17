#!/usr/bin/env python3
"""Assemble docs/ and weeks/ into one Markdown file (the input of the PDF and Word build).

Usage: python3 scripts/assemble.py [output.md]
"""
import json, re, sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))

def unshift(t, d):
    out = []
    for l in t.split('\n'):
        m = re.match(r'^(#{1,6}) (.*)$', l)
        if m:
            l = '#' * (len(m.group(1)) + d) + ' ' + m.group(2)
        out.append(l)
    return '\n'.join(out)

def assemble():
    parts = []
    for d in man['docs']:
        t = open(os.path.join(ROOT, d['file']), encoding='utf8').read().rstrip('\n')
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
        t = open(os.path.join(ROOT, w['file']), encoding='utf8').read().rstrip('\n')
        parts.append(unshift(t, w['shift']))
    out = '\n\n'.join(parts)
    return out + ('\n' if man['trailing_newline'] else '')

if __name__ == '__main__':
    out = assemble()
    if len(sys.argv) > 1:
        open(sys.argv[1], 'w', encoding='utf8').write(out)
    else:
        sys.stdout.write(out)
