"""MkDocs hooks: fill in live counts and week cards on the home page, add a Week/Day eyebrow to lessons."""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAN = json.load(open(os.path.join(ROOT, 'scripts', 'manifest.json'), encoding='utf8'))
LOAD = {1: 'Medium', 2: 'Heavy', 3: 'Heavy', 13: 'Light', 14: 'Light', 15: 'Heavy', 16: 'Heavy'}
_stats = {}

def plain(title):
    t = title.replace('\\pm', '±').replace('\\theta', 'θ').replace('\\sin', 'sin').replace('\\cos', 'cos')
    return re.sub(r'[$\\]', '', t)

def stats():
    if _stats: return _stats
    lessons = problems = 0
    ready = [w['dir'] for w in MAN['weeks'] if w.get('lessons')]
    for p in [p for d in ready for p in glob.glob(os.path.join(ROOT, d, 'day-*.md'))]:
        t = open(p, encoding='utf8').read()
        if '## Study notes' in t: lessons += 1
        problems += len(re.findall(r'<summary>Solution', t))
    figures = sum(len(glob.glob(os.path.join(ROOT, 'docs', 'assets', 'figures', 'w%02d' % w['n'], '*.svg')))
                  for w in MAN['weeks'] if w.get('lessons'))
    _stats.update(lessons=lessons, problems=problems, figures=figures, weeks_ready=len(ready))
    return _stats

def week_cards():
    out = ['<div class="mf-weeks">']
    for w in MAN['weeks']:
        n = w['n']
        ld = LOAD.get(n, 'Medium')
        href = 'weeks/%s/' % os.path.basename(w['dir'])
        status = ('<span class="mf-status mf-ready">Lessons</span>' if w.get('lessons')
                  else '<span class="mf-status mf-plan">Plan</span>')
        out.append('<a class="mf-week" href="%s"><span class="mf-week-n">%02d</span><span class="mf-week-t">%s</span>'
                   '<span class="mf-week-meta"><span class="mf-load mf-%s">%s</span>%s<span data-mf-week="%02d"></span></span></a>'
                   % (href, n, html.escape(w['title']), ld.lower(), ld, status, n))
    out.append('</div>')
    return '\n'.join(out)

def separate_display_math(md):
    """Arithmatex renders $$...$$ as display math only when it stands as its own block.
    The sources often put $$...$$ lines straight after a sentence (fine on GitHub), so add the
    blank lines here. Code fences are left alone."""
    lines, out, fence, i = md.split('\n'), [], False, 0
    while i < len(lines):
        l = lines[i]
        if l.lstrip().startswith('```'):
            fence = not fence
        pm = re.match(r'^(\s*(?:>\s?)*)\$\$', l)      # also inside "> " blockquotes
        if fence or not pm:
            out.append(l); i += 1; continue
        pre = pm.group(1)
        blank = pre.rstrip()                    # '' or '>' : an empty line at the same quote depth
        body = l[len(pre):].strip()
        j = i                                   # find the line that closes the block
        if not (body.endswith('$$') and len(body) > 2):
            j = i + 1
            while j < len(lines) and not lines[j].rstrip().endswith('$$'):
                j += 1
        def empty(x): return not x.strip().lstrip('>').strip()
        if out and not empty(out[-1]):
            out.append(blank)
        out.extend(lines[i:j + 1])
        if j + 1 < len(lines) and not empty(lines[j + 1]):
            out.append(blank)
        i = j + 1
    return '\n'.join(out)

def on_page_markdown(markdown, page, config, files):
    markdown = separate_display_math(markdown)
    src = page.file.src_path.replace(os.sep, '/')
    if src == 'index.md':
        s = stats()
        markdown = markdown.replace('{{lessons}}', str(s['lessons'])).replace('{{problems}}', str(s['problems'])) \
                           .replace('{{figures}}', str(s['figures'])).replace('{{weeks_ready}}', str(s['weeks_ready'])).replace('<!--WEEK-CARDS-->', week_cards())
    m = re.match(r'weeks/week-(\d\d)-[^/]+/day-(\d)-', src)
    if m:
        n, d = int(m.group(1)), int(m.group(2))
        w = next(x for x in MAN['weeks'] if x['n'] == n)
        kind = 'Checkpoint' if d == 6 else 'Lesson'
        markdown = '<div class="mf-eyebrow">Week %d · Day %d of 6 · %s · %s</div>\n\n%s' % (n, d, html.escape(w['title']), kind, markdown)
        if not w.get('lessons'):
            note = ('<div class="mf-pending"><b>The written lesson for this day is in preparation.</b> '
                    'The day\'s plan below is complete: watch, read, do the task and check your answer. '
                    'The weeks marked Lessons show the full lesson format.</div>\n\n')
            markdown = re.sub(r'(<!-- plan:start -->)', note.replace('\\', '\\\\') + r'\1', markdown, count=1)
    return markdown
