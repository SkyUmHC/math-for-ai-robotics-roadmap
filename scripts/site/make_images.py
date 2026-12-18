#!/usr/bin/env python3
"""Draw the site illustrations (docs/assets/images/*.svg) from the course data. Pure Python, no dependencies."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'docs', 'assets', 'images')
os.makedirs(OUT, exist_ok=True)
NAVY, TEAL, GREY, LIGHT, PALE, ORANGE = '#1F3A5F', '#2A7F8E', '#5B6670', '#9CC9D1', '#E7EEF4', '#D9822B'
FONT = 'font-family="Helvetica, Arial, sans-serif"'
LOAD = {1: 'M', 2: 'H', 3: 'H', 16: 'L', 17: 'H', 18: 'H'}
def load(n): return LOAD.get(n, 'M')
LCOL = {'L': LIGHT, 'M': TEAL, 'H': NAVY}
BLOCKS = [('Foundations', [1]), ('Linear algebra', [2, 3]), ('Calculus and numerical error', [4, 5, 6]),
          ('Differential and difference equations', [7]), ('Probability, statistics, information', [8, 9, 10]),
          ('Optimization, estimation, decisions', [11, 12, 13]), ('Discrete mathematics', [14, 15]),
          ('Geometry and Fourier', [16, 17, 18])]

def write(name, w, h, body, title):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d" role="img" aria-label="%s">'
           '<title>%s</title>\n%s</svg>\n') % (w, h, w, h, title, title, body)
    open(os.path.join(OUT, name), 'w', encoding='utf8').write(svg)

# ---------------------------------------------------------------- the 18-week path
def roadmap():
    W, H = 1100, 310
    b = '<rect width="%d" height="%d" rx="14" fill="#F4F7FA"/><g %s>' % (W, H, FONT)
    x0, step = 70, 55.5
    y = 165
    b += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (x0, y, x0 + 17 * step, y, LIGHT)
    for name, weeks in BLOCKS:
        xa, xb = x0 + (weeks[0] - 1) * step - 24, x0 + (weeks[-1] - 1) * step + 24
        b += '<rect x="%.0f" y="118" width="%.0f" height="94" rx="12" fill="white" stroke="%s" stroke-width="1.5"/>' % (xa, xb - xa, PALE)
    for n in range(1, 19):
        x = x0 + (n - 1) * step
        c = LCOL[load(n)]
        b += '<circle cx="%.0f" cy="%d" r="18" fill="%s"/><text x="%.0f" y="%d" text-anchor="middle" font-size="15" font-weight="700" fill="%s">%d</text>' % (x, y, c, x, y + 5, '#1F3A5F' if load(n) == 'L' else 'white', n)
    labels = {0: ('Foundations', ''), 1: ('Linear', 'algebra'), 2: ('Calculus and', 'numerical error'), 3: ('ODEs and', 'difference eq.'),
              4: ('Probability and', 'information'), 5: ('Optimization,', 'estimation, decisions'), 6: ('Discrete', 'mathematics'), 7: ('Geometry', 'and Fourier')}
    for i, (name, weeks) in enumerate(BLOCKS):
        xc = x0 + ((weeks[0] + weeks[-1]) / 2 - 1) * step
        l1, l2 = labels[i]
        b += '<text x="%.0f" y="244" text-anchor="middle" font-size="12.5" font-weight="700" fill="%s">%s</text>' % (xc, NAVY, l1)
        if l2: b += '<text x="%.0f" y="260" text-anchor="middle" font-size="12.5" font-weight="700" fill="%s">%s</text>' % (xc, NAVY, l2)
    b += '<text x="70" y="40" font-size="22" font-weight="700" fill="%s">Eighteen weeks, one line</text>' % NAVY
    b += '<text x="70" y="64" font-size="13.5" fill="%s">Each block uses the tools of the blocks before it. Fourier comes last, once it can be treated as linear algebra.</text>' % GREY
    for k, (lab, c) in enumerate([('light week', LIGHT), ('medium week', TEAL), ('heavy week', NAVY)]):
        b += '<circle cx="%d" cy="288" r="7" fill="%s"/><text x="%d" y="293" font-size="12.5" fill="%s">%s</text>' % (70 + k * 130, c, 84 + k * 130, GREY, lab)
    b += '</g>'
    write('roadmap-line.svg', W, H, b, 'The 18-week roadmap as one line, grouped into eight blocks, with heavy and light weeks shaded')

# ---------------------------------------------------------------- the three-hour session
def session():
    W, H = 1100, 260
    b = '<rect width="%d" height="%d" rx="14" fill="#F4F7FA"/><g %s>' % (W, H, FONT)
    b += '<text x="50" y="42" font-size="22" font-weight="700" fill="%s">One session, three hours</text>' % NAVY
    b += '<text x="50" y="66" font-size="13.5" fill="%s">The same five steps every day, so a student always knows what comes next. Widths are proportional to time.</text>' % GREY
    x, total = 50, 1000
    segs = [('Watch', 60, TEAL, 'selected video portions'), ('Read', 30, NAVY, 'assigned pages'), ('Task', 75, ORANGE, 'on paper, before any answer'), ('Check', 15, GREY, 'compare, correct')]
    for name, m, c, sub in segs:
        w = total * m / 180
        b += '<rect x="%.1f" y="100" width="%.1f" height="62" rx="6" fill="%s"/>' % (x + 1, w - 2, c)
        b += '<text x="%.1f" y="127" text-anchor="middle" font-size="17" font-weight="700" fill="white">%s</text>' % (x + w / 2, name)
        b += '<text x="%.1f" y="148" text-anchor="middle" font-size="13" fill="white">%d min</text>' % (x + w / 2, m)
        b += '<text x="%.1f" y="186" text-anchor="middle" font-size="12.5" fill="%s">%s</text>' % (x + w / 2, GREY, sub)
        x += w
    b += '<text x="1050" y="215" text-anchor="end" font-size="13" fill="%s">Keep: the formulas, the corrected answers and the named mistakes go into the notebook at the end.</text>' % NAVY
    b += '<text x="50" y="215" font-size="13" fill="%s">Day 6 replaces this with a closed-notes checkpoint. Day 7 is free.</text>' % NAVY
    b += '</g>'
    write('session.svg', W, H, b, 'A three-hour session split into Watch 60 minutes, Read 30, Task 75 and Check 15')

# ---------------------------------------------------------------- the threads
THREADS = [('Linear maps and eigenvalues', [2, 3, 7, 9, 12, 16, 17]), ('Derivatives and gradients', [4, 5, 6, 11, 13]),
           ('Probability and uncertainty', [8, 9, 10, 12, 13]), ('How errors arise and spread', [3, 4, 6, 9, 15, 18]),
           ('Discrete structure', [1, 8, 14, 15]), ('Complex numbers, rotation, frequency', [1, 3, 7, 16, 17, 18])]
def threads():
    W, H = 1100, 400
    b = '<rect width="%d" height="%d" rx="14" fill="#F4F7FA"/><g %s>' % (W, H, FONT)
    b += '<text x="50" y="42" font-size="22" font-weight="700" fill="%s">Six threads run through the weeks</text>' % NAVY
    b += '<text x="50" y="66" font-size="13.5" fill="%s">The same few ideas return, so each new technique is a variation on something already learned.</text>' % GREY
    x0, step, y0, dy = 330, 40, 120, 42
    for n in range(1, 19):
        b += '<text x="%d" y="100" text-anchor="middle" font-size="12" fill="%s">%d</text>' % (x0 + (n - 1) * step, GREY, n)
    cols = [NAVY, TEAL, ORANGE, '#B8412F', GREY, '#6B4E9B']
    for i, (name, ws) in enumerate(THREADS):
        y = y0 + i * dy
        b += '<text x="50" y="%d" font-size="14" font-weight="700" fill="%s">%s</text>' % (y + 5, cols[i], name)
        b += '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-opacity="0.3" stroke-width="2"/>' % (x0, y, x0 + 17 * step, y, cols[i])
        for n in ws:
            b += '<circle cx="%d" cy="%d" r="8" fill="%s"/>' % (x0 + (n - 1) * step, y, cols[i])
    b += '</g>'
    write('threads.svg', W, H, b, 'Six threads and the weeks they appear in')

# ---------------------------------------------------------------- logo
def logo():
    b = ('<rect width="64" height="64" rx="14" fill="%s"/>'
         '<path d="M20 14 H14 V50 H20" fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M44 14 H50 V50 H44" fill="none" stroke="white" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
         '<circle cx="26" cy="24" r="3.6" fill="%s"/><circle cx="38" cy="24" r="3.6" fill="white"/>'
         '<circle cx="26" cy="40" r="3.6" fill="white"/><circle cx="38" cy="40" r="3.6" fill="%s"/>') % (NAVY, LIGHT, LIGHT)
    write('logo.svg', 64, 64, b, 'Mathematics for AI and Robotics logo: a matrix in brackets')

if __name__ == '__main__':
    roadmap(); session(); threads(); logo()
    print('images written to', OUT)
