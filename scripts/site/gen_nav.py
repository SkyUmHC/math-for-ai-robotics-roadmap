#!/usr/bin/env python3
"""Write the navigation of mkdocs.yml (between '# nav:start' and '# nav:end') from the manifest and the files on disk."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
man = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))

def plain(t):
    t = t.replace('\\pm', '±').replace('\\theta', 'θ').replace('\\sin', 'sin').replace('\\cos', 'cos')
    return re.sub(r'[$\\]', '', t)
def q(s): return '"' + s.replace('"', '\\"') + '"'

L = ['nav:', '  - Home: index.md', '  - Start here: start-here.md', '  - The roadmap:']
for f, t in [('key-idea-and-strengths', 'Key idea and strengths'), ('why-learn-this', 'Why learn this mathematics'),
             ('course-map', '17-week course map'), ('how-to-read-the-plan', 'How to read the plan'),
             ('design-decisions', 'Design decisions'), ('conventions', 'Conventions'), ('resource-verification', 'Resource verification')]:
    L.append('    - %s: guide/%s.md' % (q(t), f))
groups = [('Weeks 1-6', range(1, 7)), ('Weeks 7-12', range(7, 13)), ('Weeks 13-17', range(13, 18))]
for gname, rng in groups:
    L.append('  - %s:' % q(gname))
    for w in man['weeks']:
        if w['n'] not in rng: continue
        d = os.path.relpath(os.path.join(ROOT, w['dir']), os.path.join(ROOT, 'docs')).replace(os.sep, '/')
        L.append('    - %s:' % q('Week %d. %s' % (w['n'], w['title'])))
        L.append('      - %s/index.md' % d)
        for dd in w['days']:
            L.append('      - %s: %s/%s' % (q('Day %d. %s' % (dd['n'], plain(dd['title']))), d, dd['file']))
        for f, t in (('reference.md', 'Reference sheet'), ('lab.md', 'Computational lab')):
            if os.path.exists(os.path.join(ROOT, w['dir'], f)):
                L.append('      - %s: %s/%s' % (q(t), d, f))
        if os.path.exists(os.path.join(ROOT, w['dir'], 'teaching-guide.md')):
            L.append('      - %s: %s/teaching-guide.md' % (q('Teaching guide'), d))
L.append('  - For teachers and authors:')
L.append('    - "How a teacher teaches with this roadmap": guide/teaching-guide.md')
L.append('    - "Authoring guide": guide/authoring-guide.md')
block = '# nav:start\n' + '\n'.join(L) + '\n# nav:end'
p = os.path.join(ROOT, 'mkdocs.yml')
s = open(p, encoding='utf8').read()
s = re.sub(r'# nav:start.*?# nav:end', lambda m: block, s, flags=re.S)
open(p, 'w', encoding='utf8').write(s)
print('nav written')
