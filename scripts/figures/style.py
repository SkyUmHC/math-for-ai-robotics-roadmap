"""Shared look for every figure in the roadmap. Import this, never set colours by hand.

    from style import plt, np, NAVY, TEAL, ORANGE, new_fig, save

`save(fig, week, name)` writes docs/assets/figures/wNN/name.svg. Output is deterministic, so
re-running a figure script produces a byte-identical file.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

NAVY, TEAL, GREY = '#1F3A5F', '#2A7F8E', '#5B6670'
ORANGE, RED, LIGHT, PALE = '#D9822B', '#B8412F', '#9CC9D1', '#E7EEF4'
COLORS = [NAVY, TEAL, ORANGE, RED, GREY, LIGHT]

plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': 'white', 'savefig.facecolor': 'white',
    'font.family': 'DejaVu Sans', 'font.size': 10, 'mathtext.fontset': 'dejavusans',
    'axes.edgecolor': GREY, 'axes.labelcolor': NAVY, 'axes.titlecolor': NAVY,
    'axes.titleweight': 'bold', 'axes.titlesize': 11, 'axes.labelsize': 10,
    'xtick.color': GREY, 'ytick.color': GREY, 'text.color': NAVY,
    'axes.spines.top': False, 'axes.spines.right': False,
    'axes.grid': True, 'grid.color': '#DCE3EA', 'grid.linewidth': 0.7,
    'axes.prop_cycle': matplotlib.cycler(color=COLORS),
    'lines.linewidth': 2.0, 'legend.frameon': False,
    'svg.fonttype': 'path', 'svg.hashsalt': 'math-for-ai-robotics',
})

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def new_fig(w=6.4, h=3.6, **kw):
    """Return (fig, ax) at the standard size. Width 6.4 inches fits a lesson page."""
    return plt.subplots(figsize=(w, h), constrained_layout=True, **kw)

def save(fig, week, name):
    d = os.path.join(ROOT, 'docs', 'assets', 'figures', 'w%02d' % week)
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name + '.svg')
    fig.savefig(p, format='svg', metadata={'Date': None, 'Creator': 'roadmap figures'})
    plt.close(fig)
    return p
