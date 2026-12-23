"""Figures for Week 4 (Single-Variable Calculus and Numerical Error). Every curve is computed here."""
from math import factorial
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

U = 2.0 ** -53          # unit roundoff
EPS = 2.0 ** -52        # spacing above 1

def tail_exp(h, n):
    """Exact-ish remainder of the degree-n Taylor polynomial of e^h: the sum of the omitted terms."""
    return sum(h ** k / factorial(k) for k in range(n + 1, n + 40))

def trap(f, a, b, n):
    x = np.linspace(a, b, n + 1); h = (b - a) / n; y = f(x)
    return h * (y.sum() - (y[0] + y[-1]) / 2)

def simpson(f, a, b, n):
    x = np.linspace(a, b, n + 1); h = (b - a) / n; y = f(x)
    return h / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

def midpoint(f, a, b, n):
    h = (b - a) / n
    return h * f(a + h * (np.arange(n) + 0.5)).sum()

def left(f, a, b, n):
    h = (b - a) / n
    return h * f(a + h * np.arange(n)).sum()

# ---------------------------------------------------------------- Day 1
@fig
def d1_linear_quadratic():
    """ln x with its tangent line and parabola at 1, and the two errors against the step."""
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.4, 3.4), constrained_layout=True)
    x = np.linspace(0.35, 2.2, 300)
    ax.plot(x, np.log(x), color=NAVY, lw=2.4, label=r'$\ln x$')
    ax.plot(x, x - 1, color=ORANGE, lw=1.8, label='linear: $x-1$')
    ax.plot(x, (x - 1) - (x - 1) ** 2 / 2, color=TEAL, lw=1.8, label='quadratic')
    ax.plot([1], [0], 'o', color=RED, ms=5, zorder=4)
    ax.set_ylim(-1.3, 1.3); ax.set_xlim(0.35, 2.2)
    ax.set_xlabel('$x$'); ax.set_title('Tangent line and parabola at $x=1$')
    ax.legend(loc='lower right', fontsize=8.5)
    h = np.logspace(-3, -0.7, 40)
    e1 = np.abs(np.log1p(h) - h)
    e2 = np.abs(np.log1p(h) - (h - h ** 2 / 2))
    bx.loglog(h, e1, color=ORANGE, label='linear error')
    bx.loglog(h, e2, color=TEAL, label='quadratic error')
    bx.text(2.2e-3, 3e-6 * 1.8, 'slope 2', color=ORANGE, fontsize=9, rotation=33)
    bx.text(2.2e-3, 5e-11 * 2, 'slope 3', color=TEAL, fontsize=9, rotation=47)
    bx.set_xlabel('step $h$'); bx.set_ylabel(r'error of the estimate of $\ln(1+h)$')
    bx.set_title('Error against step'); bx.legend(loc='lower right', fontsize=8.5)
    return save(fg, 4, 'd1-linear-quadratic')

@fig
def d1_tanh_gain():
    """tanh and its slope: where the graph is flat the slope, and so the gain, is nearly zero."""
    fg, ax = new_fig(6.4, 3.4)
    x = np.linspace(-5, 5, 400)
    ax.plot(x, np.tanh(x), color=NAVY, label=r'$y=\tanh x$')
    ax.plot(x, 1 - np.tanh(x) ** 2, color=ORANGE, label=r"slope $y'=1-\tanh^2 x$")
    for a in (0, 2, 4):
        ax.plot([a], [1 - np.tanh(a) ** 2], 'o', color=RED, ms=5, zorder=4)
        ax.annotate('%.4g' % (1 - np.tanh(a) ** 2), (a, 1 - np.tanh(a) ** 2), textcoords='offset points',
                    xytext=(6, 6), fontsize=9, color=RED)
    ax.set_xlabel('$x$'); ax.set_ylim(-1.15, 1.2)
    ax.set_title('Where the curve is flat, the slope is almost zero')
    ax.legend(loc='lower right')
    return save(fg, 4, 'd1-tanh-gain')

# ---------------------------------------------------------------- Day 2
@fig
def d2_sin_polys():
    """sin x against its Taylor polynomials of degree 1, 3, 5, 7, 9."""
    fg, ax = new_fig(6.4, 3.8)
    x = np.linspace(-7, 7, 700)
    ax.plot(x, np.sin(x), color=NAVY, lw=3.0, label=r'$\sin x$', zorder=5)
    cols = [LIGHT, TEAL, ORANGE, RED, GREY]
    for deg, c in zip((1, 3, 5, 7, 9), cols):
        p = sum((-1) ** k * x ** (2 * k + 1) / factorial(2 * k + 1) for k in range((deg - 1) // 2 + 1))
        ax.plot(x, p, color=c, lw=1.6, label='degree %d' % deg)
    ax.set_ylim(-2.6, 2.6); ax.set_xlim(-7, 7)
    ax.set_xlabel('$x$'); ax.set_title('Each extra term widens the region where the polynomial follows $\\sin x$')
    ax.title.set_fontsize(10)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.17), ncol=6, fontsize=8.5, columnspacing=1.0, handlelength=1.4)
    return save(fg, 4, 'd2-sin-polys')

@fig
def d2_terms():
    """Size of the term x^k / k! against k for three values of x."""
    fg, ax = new_fig(6.4, 3.5)
    k = np.arange(0, 41)
    for xv, c in ((1, TEAL), (5, ORANGE), (10, RED)):
        t = np.array([xv ** int(j) / factorial(int(j)) for j in k])
        ax.semilogy(k, t, 'o-', color=c, ms=3.5, lw=1.4, label='$x=%d$' % xv)
    ax.set_ylim(1e-18, 1e5)
    ax.set_xlabel('$k$'); ax.set_ylabel('$x^k/k!$')
    ax.set_title('The terms grow first, then fall faster than any geometric series')
    ax.title.set_fontsize(10)
    ax.legend(loc='upper right')
    return save(fg, 4, 'd2-terms')

# ---------------------------------------------------------------- Day 3
@fig
def d3_error_laws():
    """Left: remainder of the degree-n polynomial of e^h against h (slope n+1). Right: e^x at x = 2, error and bound against the degree."""
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.6, 3.5), constrained_layout=True)
    h = np.logspace(-1.3, 0.3, 40)
    for n, c in zip((1, 2, 3, 4), (ORANGE, TEAL, NAVY, RED)):
        ax.loglog(h, [tail_exp(v, n) for v in h], color=c, label='$n=%d$' % n)
    ax.set_xlabel('$h$'); ax.set_ylabel('remainder of $e^h$')
    ax.set_title('Remainder $\\sim h^{n+1}$'); ax.legend(loc='lower right', fontsize=8.5)
    ns = np.arange(1, 21)
    act = [tail_exp(2.0, int(n)) for n in ns]
    bnd = [np.e ** 2 * 2.0 ** (int(n) + 1) / factorial(int(n) + 1) for n in ns]
    bx.semilogy(ns, bnd, 's--', color=ORANGE, ms=4, label='bound ($M=e^2$)')
    bx.semilogy(ns, act, 'o-', color=NAVY, ms=4, label='actual error')
    bx.axhline(1e-5, color=GREY, ls=':', lw=1)
    bx.text(1.2, 1.6e-5, r'$10^{-5}$', color=GREY, fontsize=9)
    bx.set_xlabel('degree $n$'); bx.set_title('$e^{x}$ at $x=2$: bound and error')
    bx.legend(loc='upper right', fontsize=8.5)
    return save(fg, 4, 'd3-error-laws')

# ---------------------------------------------------------------- Day 4
@fig
def d4_rules():
    """The trapezoid rule and Simpson's rule with two subintervals on sin x over [0, pi]."""
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.6, 3.3), constrained_layout=True)
    a, b, n = 0.0, np.pi, 2
    xs = np.linspace(a, b, 300); xn = np.linspace(a, b, n + 1)
    for axx in (ax, bx):
        axx.plot(xs, np.sin(xs), color=NAVY, lw=2.4)
        axx.plot(xn, np.sin(xn), 'o', color=RED, ms=5, zorder=4)
        axx.set_xticks(xn); axx.set_xticklabels(['0', r'$\pi/2$', r'$\pi$'])
        axx.set_ylim(-0.05, 1.12)
    ax.fill_between(xn, 0, np.sin(xn), color=LIGHT, alpha=0.55)
    ax.plot(xn, np.sin(xn), color=TEAL, lw=2.0)
    ax.set_title('Trapezoid, $n=2$: straight tops')
    c = np.polyfit(xn, np.sin(xn), 2)
    bx.plot(xs, np.polyval(c, xs), color=ORANGE, lw=2.0)
    bx.fill_between(xs, 0, np.polyval(c, xs), color=ORANGE, alpha=0.18)
    bx.set_title('Simpson, $n=2$: one parabola')
    return save(fg, 4, 'd4-rules')

@fig
def d4_convergence():
    """Error of four rules for the integral of e^x on [0,1] against the step h."""
    fg, ax = new_fig(6.4, 3.9)
    ex = np.e - 1
    ns = np.array([2 ** k for k in range(1, 15)])
    h = 1.0 / ns
    for fn, lab, c, mk in ((left, 'left rectangles', RED, 'v'), (midpoint, 'midpoint', GREY, 's'),
                           (trap, 'trapezoid', TEAL, 'o'), (simpson, "Simpson", NAVY, 'D')):
        err = np.array([abs(fn(np.exp, 0.0, 1.0, int(n)) - ex) for n in ns])
        ok = err > 0
        ax.loglog(h[ok], err[ok], mk + '-', color=c, ms=4, lw=1.4, label=lab)
    for p, y0, lab in ((1, 0.8, '$h$'), (2, 0.25, '$h^2$'), (4, 0.02, '$h^4$')):
        ax.loglog([1, 1e-4], [y0, y0 * 1e-4 ** p], ':', color=GREY, lw=1)
    ax.axhline(2.2e-16, color=ORANGE, ls='--', lw=1)
    ax.text(2e-4, 3.5e-16, r'rounding floor $\approx 2\times10^{-16}$', color=ORANGE, fontsize=8.5)
    ax.set_xlabel('step $h$'); ax.set_ylabel('absolute error'); ax.set_ylim(1e-17, 3)
    ax.set_title('Error falls like $h$, $h^2$, $h^2$, $h^4$ until rounding takes over')
    ax.title.set_fontsize(10)
    ax.legend(loc='upper left', fontsize=8.5, ncol=2)
    return save(fg, 4, 'd4-convergence')

# ---------------------------------------------------------------- Day 5
@fig
def d5_toy_line():
    """The positive numbers of a toy floating-point system with p = 3 and exponents -1..2 on a number line."""
    p, emin, emax = 3, -1, 2
    nums = [(1 + k * 2.0 ** (1 - p)) * 2.0 ** e for e in range(emin, emax + 1) for k in range(2 ** (p - 1))]
    fg, ax = new_fig(6.4, 2.0)
    ax.axhline(0, color=GREY, lw=1.0, zorder=1)
    ax.plot([0], [0], 'o', color=GREY, ms=4, zorder=3)
    for v in nums:
        pow2 = v in (0.5, 1.0, 2.0, 4.0)
        ax.plot([v, v], [-0.18, 0.18], color=RED if pow2 else NAVY, lw=2.0 if pow2 else 1.4, zorder=2)
    cols = (TEAL, ORANGE, NAVY, RED)
    for e, c, lab in zip(range(emin, emax + 1), cols, ('1/8', '1/4', '1/2', '1')):
        lo, hi = 2.0 ** e, 2.0 ** (e + 1) - 2.0 ** (e + 1 - p)
        ax.plot([lo, hi], [0.42, 0.42], color=c, lw=1.4)
        ax.text((lo + hi) / 2, 0.52, 'gap ' + lab, color=c, ha='center', va='bottom', fontsize=9)
    ax.set_xticks([0, 0.5, 1, 2, 4, 7]); ax.set_xticklabels(['0', '0.5', '1', '2', '4', '7'])
    ax.set_yticks([]); ax.set_xlim(-0.2, 7.6); ax.set_ylim(-0.4, 0.95)
    ax.spines['left'].set_visible(False); ax.grid(False)
    ax.set_title('Toy system, $p=3$: four numbers between consecutive powers of 2')
    ax.title.set_fontsize(10)
    return save(fg, 4, 'd5-toy-line')

@fig
def d5_spacing():
    """Spacing of the doubles: absolute spacing and spacing relative to x, in units of u."""
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.6, 3.4), constrained_layout=True)
    xl = np.logspace(0, 6, 3000)
    ax.loglog(xl, np.spacing(xl), color=NAVY)
    ax.loglog(xl, xl * EPS, '--', color=GREY, lw=1, label=r'$\epsilon x$')
    ax.loglog(xl, xl * U, '--', color=GREY, lw=1, label='$ux$')
    ax.set_xlabel('$x$'); ax.set_ylabel('spacing to the next double')
    ax.set_title('Absolute spacing'); ax.legend(loc='upper left', fontsize=8.5)
    x = np.linspace(1, 33, 4000)
    bx.plot(x, np.spacing(x) / x / U, color=TEAL)
    bx.axhline(2, color=ORANGE, ls='--', lw=1); bx.axhline(1, color=RED, ls='--', lw=1)
    bx.text(18, 2.03, r'$\epsilon/u=2$', color=ORANGE, fontsize=9)
    bx.text(18, 0.97, r'$u/u=1$', color=RED, fontsize=9, va='top')
    bx.set_ylim(0.8, 2.25)
    bx.set_xlabel('$x$'); bx.set_ylabel('relative spacing, in units of $u$')
    bx.set_title('Relative spacing')
    return save(fg, 4, 'd5-spacing')

@fig
def d5_cancellation():
    """(1 - cos x)/x^2 computed naively and by the stable form, and the relative error of the naive form."""
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.6, 3.5), constrained_layout=True)
    x = np.logspace(-8, -1, 200)
    naive = (1 - np.cos(x)) / x ** 2
    stable = 2 * np.sin(x / 2) ** 2 / x ** 2
    ax.semilogx(x, stable, color=NAVY, lw=2.6, label='stable form')
    ax.semilogx(x, naive, color=RED, lw=1.2, label='naive form')
    ax.set_ylim(-0.1, 1.15); ax.set_xlabel('$x$'); ax.set_title('Value of $(1-\\cos x)/x^2$')
    ax.legend(loc='upper right', fontsize=8.5)
    rel = np.abs(naive - stable) / stable
    ok = rel > 0
    bx.loglog(x[ok], rel[ok], '.', color=RED, ms=4, label='naive form, measured')
    bx.loglog(x, 2 * U / x ** 2, '--', color=GREY, lw=1.4, label=r'prediction $2u/x^2$')
    bx.set_ylim(1e-17, 10); bx.set_xlabel('$x$'); bx.set_title('Relative error of the naive form')
    bx.legend(loc='upper right', fontsize=8.5)
    return save(fg, 4, 'd5-cancellation')

@fig
def d5_fd_ucurve():
    """Forward and central difference of sin at x = 1 against the step h."""
    fg, ax = new_fig(6.4, 3.9)
    h = np.logspace(-1, -16, 150)
    fw = np.abs((np.sin(1 + h) - np.sin(1)) / h - np.cos(1))
    ce = np.abs((np.sin(1 + h) - np.sin(1 - h)) / (2 * h) - np.cos(1))
    fw = np.maximum(fw, 1e-18); ce = np.maximum(ce, 1e-18)
    ax.loglog(h, fw, '.', color=ORANGE, ms=4, label='forward difference')
    ax.loglog(h, ce, '.', color=TEAL, ms=4, label='central difference')
    ax.loglog(h, h * np.sin(1) / 2, '-', color=ORANGE, lw=0.9, alpha=0.8)
    ax.loglog(h, h ** 2 * np.cos(1) / 6, '-', color=TEAL, lw=0.9, alpha=0.8)
    ax.loglog(h, U / h, '--', color=GREY, lw=1.2, label=r'rounding, about $u/h$')
    ax.set_ylim(1e-13, 1); ax.set_xlim(1e-16, 1e-1)
    ax.set_xlabel('step $h$'); ax.set_ylabel(r'error in the estimate of $\cos 1$')
    ax.set_title('Truncation error falls with $h$, rounding error rises as $h$ shrinks')
    ax.title.set_fontsize(10)
    ax.legend(loc='upper right', fontsize=8.5)
    return save(fg, 4, 'd5-fd-ucurve')

if __name__ == '__main__':
    for f in FIGS:
        print(f())
