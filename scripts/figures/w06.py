"""Figures for Week 6 (Matrix Calculus and Computation)."""
from matplotlib.patches import FancyBboxPatch
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

# ---------------------------------------------------------------- Day 1
@fig
def d1_jacobian():
    """The Jacobian maps a small square to (nearly) a parallelogram."""
    g = lambda u, v: (u + 0.5 * v ** 2, v - 0.5 * u ** 2)
    p = np.array([1.0, 1.0]); s = 0.6
    J = np.array([[1.0, p[1]], [-p[0], 1.0]])
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.4), constrained_layout=True)
    ts = np.linspace(0, 1, 4); fine = np.linspace(0, 1, 60)
    gp = np.array(g(*p))
    for t in ts:
        a1.plot(p[0] + s * fine, np.full_like(fine, p[1] + s * t), color=NAVY, lw=1.3)
        a1.plot(np.full_like(fine, p[0] + s * t), p[1] + s * fine, color=NAVY, lw=1.3)
        x, y = g(p[0] + s * fine, np.full_like(fine, p[1] + s * t)); a2.plot(x, y, color=TEAL, lw=1.8)
        x, y = g(np.full_like(fine, p[0] + s * t), p[1] + s * fine); a2.plot(x, y, color=TEAL, lw=1.8)
        lin = lambda a, b: gp[:, None] + J @ np.vstack([s * a, s * b])
        l1 = lin(fine, np.full_like(fine, t)); a2.plot(l1[0], l1[1], color=ORANGE, lw=1.1, ls='--')
        l2 = lin(np.full_like(fine, t), fine); a2.plot(l2[0], l2[1], color=ORANGE, lw=1.1, ls='--')
    a1.plot(*p, 'o', color=RED, ms=5); a2.plot(*gp, 'o', color=RED, ms=5)
    a1.text(p[0] - 0.03, p[1] - 0.05, r'$x_0$', color=RED, ha='right', va='top'); a2.text(gp[0] - 0.05, gp[1] - 0.05, r'$g(x_0)$', color=RED, ha='right', va='top')
    a1.set_title('Small square with corner $x_0$'); a2.set_title('Image (teal), $g(x_0)+Jh$ (orange)')
    for a in (a1, a2): a.set_aspect('equal'); a.set_xlabel(r'$x_1$' if a is a1 else r'$g_1$'); a.set_ylabel(r'$x_2$' if a is a1 else r'$g_2$')
    a1.set_xlim(0.7, 1.7); a1.set_ylim(0.7, 1.7)
    a2.set_xlim(1.0, 3.0); a2.set_ylim(-0.5, 1.5)
    return save(fg, 6, 'd1-jacobian')

# ---------------------------------------------------------------- Day 2
@fig
def d2_outer_product():
    """The gradient 2 r x^T is an outer product: every row is a multiple of x^T."""
    r = np.array([2.0, -1.0, 3.0]); x = np.array([1.0, 0.0, -2.0, 1.0]); G = np.outer(r, x) + 0.0
    fg, (a0, a1, a2) = plt.subplots(1, 3, figsize=(6.4, 2.9), gridspec_kw={'width_ratios': [1, 4, 4]}, constrained_layout=True)
    def show(ax, M, title):
        ax.imshow(M, cmap='RdBu_r', vmin=-7, vmax=7, aspect='equal')
        for (i, j), v in np.ndenumerate(M):
            ax.text(j, i, '%g' % (v + 0.0), ha='center', va='center', fontsize=10, color=NAVY if abs(v) < 4.5 else 'white')
        ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.set_title(title, fontsize=10)
    show(a0, r[:, None], r'$r$ ($3\times1$)')
    show(a1, x[None, :], r'$x^\top$ ($1\times4$)')
    show(a2, G, r'$r\,x^\top$ ($3\times4$)')
    a1.set_aspect('equal')
    return save(fg, 6, 'd2-outer-product')

# ---------------------------------------------------------------- Day 3
def draw_graph(ax, nodes, edges, fwd, bwd, elabels, xlim, ylim, w=1.25, h=0.62, fs=10.5):
    """nodes: name -> (x, y, text). fwd/bwd: name -> math strings. elabels: (src, dst) -> (text, dx, dy)."""
    boxes = {}
    for k, (x, y, t) in nodes.items():
        b = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc=PALE, ec=NAVY, lw=1.4, zorder=2)
        ax.add_patch(b); boxes[k] = b
        ax.text(x, y, fwd[k], ha='center', va='center', fontsize=fs, color=NAVY, zorder=3)
        ax.text(x, y - h / 2 - 0.2, bwd[k], ha='center', va='center', fontsize=fs - 0.5, color=ORANGE, zorder=3)
    for s, d in edges:
        xs, ys, _ = nodes[s]; xd, yd, _ = nodes[d]
        ax.annotate('', xy=(xd, yd), xytext=(xs, ys), zorder=1,
                    arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.5, patchA=boxes[s], patchB=boxes[d], shrinkA=2, shrinkB=2))
        t, dx, dy = elabels[(s, d)]
        ax.text((xs + xd) / 2 + dx, (ys + yd) / 2 + dy, t, fontsize=9, color=TEAL, ha='center', va='center',
                bbox=dict(fc='white', ec='none', pad=0.6), zorder=4)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect('equal'); ax.axis('off')

@fig
def d3_graph_example():
    """f = (x y + y)^2 at (3,2): forward values and adjoints."""
    fg, ax = new_fig(6.4, 3.3)
    nodes = {'x': (0.8, 2.3, 'x'), 'y': (0.8, 0.45, 'y'), 'u': (3.3, 2.3, 'u'), 'v': (5.5, 1.1, 'v'), 'f': (8.0, 1.1, 'f')}
    fwd = {'x': r'$x=3$', 'y': r'$y=2$', 'u': r'$u=xy=6$', 'v': r'$v=u+y=8$', 'f': r'$f=v^2=64$'}
    bwd = {'x': r'$\bar x=32$', 'y': r'$\bar y=64$', 'u': r'$\bar u=16$', 'v': r'$\bar v=16$', 'f': r'$\bar f=1$'}
    edges = [('x', 'u'), ('y', 'u'), ('u', 'v'), ('y', 'v'), ('v', 'f')]
    el = {('x', 'u'): (r'$y=2$', 0, 0.2), ('y', 'u'): (r'$x=3$', -0.45, 0.1), ('u', 'v'): (r'$1$', 0.35, 0.2),
          ('y', 'v'): (r'$1$', 0.0, -0.22), ('v', 'f'): (r'$2v=16$', 0, 0.3)}
    draw_graph(ax, nodes, edges, fwd, bwd, el, (-0.2, 8.9), (-0.5, 3.0), w=1.55)
    ax.set_title('Forward values (navy), adjoints (orange), local derivatives (teal)', fontsize=10)
    return save(fg, 6, 'd3-graph-example')

@fig
def d3_sigmoid_neuron():
    """One sigmoid neuron with squared loss: w=0.5, x=2, b=-1, t=1."""
    fg, ax = new_fig(6.4, 3.1)
    nodes = {'w': (0.9, 3.0, 'w'), 'x': (0.9, 1.5, 'x'), 'b': (0.9, 0.0, 'b'), 'm': (3.6, 2.25, 'm'), 'z': (6.3, 1.1, 'z'),
             'a': (9.0, 1.1, 'a'), 'L': (11.5, 1.1, 'L')}
    fwd = {'w': r'$w=0.5$', 'x': r'$x=2$', 'b': r'$b=-1$', 'm': r'$m=wx=1$', 'z': r'$z=m+b=0$', 'a': r'$a=\sigma(z)=0.5$', 'L': r'$L=0.25$'}
    bwd = {'w': r'$\bar w=-0.5$', 'x': r'$\bar x=-0.125$', 'b': r'$\bar b=-0.25$', 'm': r'$\bar m=-0.25$', 'z': r'$\bar z=-0.25$',
           'a': r'$\bar a=-1$', 'L': r'$\bar L=1$'}
    edges = [('w', 'm'), ('x', 'm'), ('m', 'z'), ('b', 'z'), ('z', 'a'), ('a', 'L')]
    el = {('w', 'm'): (r'$2$', 0.0, 0.28), ('x', 'm'): (r'$0.5$', 0.0, -0.28), ('m', 'z'): (r'$1$', 0.25, 0.3),
          ('b', 'z'): (r'$1$', 0.0, -0.3), ('z', 'a'): (r'$0.25$', 0, 0.3), ('a', 'L'): (r'$-1$', 0, 0.3)}
    draw_graph(ax, nodes, edges, fwd, bwd, el, (-0.3, 12.6), (-1.0, 3.6), w=1.9, h=0.7, fs=9)
    ax.set_title('One neuron, target $t=1$: adjoint = upstream value times local derivative', fontsize=10)
    return save(fg, 6, 'd3-sigmoid-neuron')

# ---------------------------------------------------------------- Day 4
@fig
def d4_layer_flow():
    """Forward and backward pass through X -> H -> A -> Y -> L."""
    fg, ax = new_fig(6.4, 3.4)
    names = [r'$X$', r'$H=XW_1$', r'$A=\mathrm{relu}(H)$', r'$Y=AW_2$', r'$L$']
    shapes = [r'$n\times d$', r'$n\times h$', r'$n\times h$', r'$n\times m$', r'scalar']
    xs = np.linspace(0.9, 9.1, 5)
    for i, (x, n, s) in enumerate(zip(xs, names, shapes)):
        ax.add_patch(FancyBboxPatch((x - 0.78, 2.15), 1.56, 0.9, boxstyle='round,pad=0.02,rounding_size=0.12', fc=PALE, ec=NAVY, lw=1.4))
        ax.text(x, 2.72, n, ha='center', va='center', fontsize=9, color=NAVY)
        ax.text(x, 2.38, s, ha='center', va='center', fontsize=8, color=GREY)
        if i < 4:
            ax.annotate('', xy=(xs[i + 1] - 0.8, 2.6), xytext=(x + 0.8, 2.6), arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=1.6))
    ax.text(0.0, 3.5, 'Forward', color=NAVY, fontsize=10, fontweight='bold')
    ax.text(0.0, 1.55, 'Backward', color=ORANGE, fontsize=10, fontweight='bold')
    bw = [r'$\bar X=\bar H W_1^\top$', r'$\bar H=\bar A\odot[H>0]$', r'$\bar A=\bar Y W_2^\top$', r'$\bar Y$ (given by $L$)']
    for i, t in enumerate(bw):
        x = xs[i]
        ax.add_patch(FancyBboxPatch((x - 0.82, 0.55), 1.64, 0.7, boxstyle='round,pad=0.02,rounding_size=0.12', fc='white', ec=ORANGE, lw=1.4))
        ax.text(x, 0.9, t, ha='center', va='center', fontsize=8.2, color=NAVY)
        if i > 0:
            ax.annotate('', xy=(xs[i - 1] + 0.84, 0.9), xytext=(x - 0.84, 0.9), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.6))
    ax.text(xs[1], 0.05, r'$\bar W_1=X^\top\bar H$', ha='center', fontsize=8.8, color=RED)
    ax.text(xs[3], 0.05, r'$\bar W_2=A^\top\bar Y$', ha='center', fontsize=8.8, color=RED)
    ax.annotate('', xy=(xs[1], 0.35), xytext=(xs[1], 0.52), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2))
    ax.annotate('', xy=(xs[3], 0.35), xytext=(xs[3], 0.52), arrowprops=dict(arrowstyle='-|>', color=RED, lw=1.2))
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.3, 3.8); ax.axis('off')
    ax.set_title('Each backward box has the shape of the forward quantity it belongs to', fontsize=10)
    return save(fg, 6, 'd4-layer-flow')

# ---------------------------------------------------------------- Day 5
@fig
def d5_overflow():
    """log10 of e^x against x, with the largest finite number of each format."""
    fg, ax = new_fig(6.4, 3.5)
    x = np.linspace(0, 800, 400); ax.plot(x, x / np.log(10), color=NAVY, lw=2.2)
    fm = {'half': np.finfo(np.float16).max, 'single': float(np.finfo(np.float32).max), 'double': float(np.finfo(np.float64).max)}
    cols = {'half': RED, 'single': ORANGE, 'double': TEAL}
    for k, v in fm.items():
        L = np.log10(v); xt = np.log(v)
        ax.axhline(L, color=cols[k], ls='--', lw=1.3); ax.plot([xt], [L], 'o', color=cols[k], ms=6, zorder=5)
        xr = 700 if k == 'double' else 795
        ax.text(xr, L + 9, '%s: $x=%.2f$, largest value about $10^{%.1f}$' % (k, xt, L), ha='right', fontsize=8.5, color=cols[k])
    ax.set_xlabel('$x$'); ax.set_ylabel(r'$\log_{10}(e^{x})$')
    ax.set_xlim(0, 800); ax.set_ylim(0, 345)
    ax.set_title(r'$e^{x}$ leaves each floating-point format at $x=\ln(\mathrm{largest\ value})$')
    return save(fg, 6, 'd5-overflow')

def quantize(r, S, Z, qmin, qmax):
    q = np.clip(np.round(r / S) + Z, qmin, qmax)
    return q, S * (q - Z)

@fig
def d5_quantizer():
    """3-bit affine quantizer, S=0.5, Z=2: staircase and error."""
    S, Z = 0.5, 2
    r = np.linspace(-1.9, 3.4, 1500); q, rh = quantize(r, S, Z, 0, 7)
    fg, (a1, a2) = plt.subplots(2, 1, figsize=(6.4, 4.4), constrained_layout=True, sharex=True, gridspec_kw={'height_ratios': [3, 2]})
    a1.plot(r, r, color=GREY, lw=1.1, ls=':'); a1.plot(r, rh, color=TEAL, lw=2.2, drawstyle='default')
    a1.plot(S * (np.arange(8) - Z), S * (np.arange(8) - Z), 'o', color=NAVY, ms=4, zorder=5)
    a1.set_ylabel(r'dequantized $\hat r$'); a1.set_title('Quantizer with $S=0.5$, $Z=2$, integers $0,\\dots,7$')
    a1.text(-1.85, 1.9, 'dots: the 8 grid values', color=NAVY, fontsize=8.5)
    a2.plot(r, r - rh, color=ORANGE, lw=1.8)
    for v in (S / 2, -S / 2): a2.axhline(v, color=RED, ls='--', lw=1.1)
    a2.text(3.35, S / 2 + 0.08, r'$+S/2$', color=RED, ha='right', fontsize=9); a2.text(3.35, -S / 2 - 0.2, r'$-S/2$', color=RED, ha='right', fontsize=9)
    a2.axvspan(-1.9, -1.25, color=PALE, zorder=0); a2.axvspan(2.75, 3.4, color=PALE, zorder=0)
    a2.text(-1.85, 0.62, 'clipped', fontsize=8.5, color=GREY); a2.text(2.78, 0.62, 'clipped', fontsize=8.5, color=GREY)
    a2.set_xlabel('$r$'); a2.set_ylabel(r'error $r-\hat r$'); a2.set_ylim(-0.95, 0.95); a2.set_xlim(-1.9, 3.4)
    return save(fg, 6, 'd5-quantizer')

@fig
def d5_ste():
    """Latent weight w moves under the straight-through estimator while y = S round(w/S) jumps."""
    S, t, eta, w = 0.25, 0.2, 0.1, 0.8
    path = []
    for _ in range(9):
        y = S * np.round(w / S); path.append((w, y)); w = w - eta * 2 * (y - t)
    path = np.array(path)
    fg, ax = new_fig(6.4, 3.8)
    ws = np.linspace(0.0, 0.95, 800); ax.plot(ws, S * np.round(ws / S), color=TEAL, lw=2.2, label=r'$y=S\,\mathrm{round}(w/S)$')
    ax.plot(ws, ws, color=GREY, ls=':', lw=1.3, label=r'$y=w$ (what the estimator pretends)')
    ax.axhline(t, color=RED, ls='--', lw=1.2); ax.text(0.94, t + 0.025, r'target $t=0.2$', color=RED, ha='right', fontsize=9)
    ax.plot(path[:, 0], path[:, 1], '-', color=ORANGE, lw=1, alpha=0.8, zorder=3)
    ax.plot(path[:, 0], path[:, 1], 'o', color=ORANGE, ms=5.5, zorder=4, label='steps $0,\\dots,8$ (learning rate 0.1)')
    ax.annotate('start $w=0.8$', (path[0, 0], path[0, 1]), xytext=(0.62, 0.92), fontsize=9, color=NAVY, arrowprops=dict(arrowstyle='-', color=GREY))
    ax.set_xlabel('latent weight $w$'); ax.set_ylabel('quantized weight $y$'); ax.set_xlim(0, 0.95); ax.set_ylim(-0.05, 1.0)
    ax.legend(loc='upper left', fontsize=8.5)
    ax.set_title('The latent weight slides smoothly; the quantized weight jumps')
    return save(fg, 6, 'd5-ste')

if __name__ == '__main__':
    for f in FIGS:
        print(f())
