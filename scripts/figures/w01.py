"""Figures for Week 1 (Foundations and Notation). One function per figure, registered with the fig decorator."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f


@fig
def d1_inverse():
    """The graph of 2^x and its inverse log_2 x are mirror images in the line y = x."""
    fg, ax = new_fig(6.0, 4.4)
    x = np.linspace(-2.5, 3.3, 300)
    ax.plot(x, 2.0 ** x, color=NAVY, label=r'$y=2^x$')
    xl = np.linspace(2.0 ** -2.5, 9.0, 600)
    ax.plot(xl, np.log2(xl), color=TEAL, label=r'$y=\log_2 x$')
    ax.plot([-2.5, 9], [-2.5, 9], color=GREY, ls='--', lw=1.4, label=r'$y=x$')
    for (u, v) in [(3, 8), (8, 3)]:
        ax.plot([u], [v], 'o', color=ORANGE, zorder=4)
    ax.plot([3, 8], [8, 3], color=ORANGE, lw=1.2, ls=':')
    ax.annotate(r'$(3,\,8)$: $2^3=8$', (3, 8), xytext=(-2.3, 8.0), color=ORANGE, fontsize=10,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.8))
    ax.annotate(r'$(8,\,3)$: $\log_2 8=3$', (8, 3), xytext=(5.6, 1.2), color=ORANGE, fontsize=10,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=0.8))
    ax.set_xlim(-2.5, 9.2); ax.set_ylim(-2.5, 9.2); ax.set_aspect('equal')
    ax.axhline(0, color=GREY, lw=0.8); ax.axvline(0, color=GREY, lw=0.8)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
    ax.legend(loc='lower right')
    ax.set_title('An inverse swaps input and output: the graph reflects in $y=x$')
    return save(fg, 1, 'd1-inverse')


@fig
def d1_logscore():
    """ln of a sequence probability is a straight line in the length; the product itself underflows."""
    fg, ax = new_fig(6.4, 3.8)
    n = np.arange(0, 2001)
    floor = np.log(np.finfo(float).tiny)
    for p, c in [(0.9, NAVY), (0.5, TEAL), (0.25, ORANGE)]:
        ax.plot(n, n * np.log(p), color=c)
    ax.axhline(floor, color=RED, ls='--', lw=1.4)
    ax.text(1990, floor + 45, r'smallest normal double, $\ln\approx-708.4$', color=RED, fontsize=9, ha='right')
    ax.text(1960, 1960 * np.log(0.9) + 75, r'$p=0.9$', color=NAVY, ha='right', fontsize=10)
    ax.text(1960, 1960 * np.log(0.5) + 75, r'$p=0.5$', color=TEAL, ha='right', fontsize=10)
    ax.text(1500, 1500 * np.log(0.25) + 110, r'$p=0.25$', color=ORANGE, ha='center', fontsize=10)
    ax.set_xlim(0, 2000); ax.set_ylim(-2900, 120)
    ax.set_xlabel('number of tokens $n$'); ax.set_ylabel(r'$\ln$ of the sequence probability')
    ax.set_title('Every token adds the same amount to the log score')
    return save(fg, 1, 'd1-logscore')


@fig
def d2_unit_circle():
    """Unit circle with reference-angle reflection, and the graph of sine used to solve sin x = 1/2."""
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.4), constrained_layout=True,
                                gridspec_kw={'width_ratios': [1.05, 1.2]})
    t = np.linspace(0, 2 * np.pi, 400)
    a1.plot(np.cos(t), np.sin(t), color=NAVY, lw=1.8)
    a1.axhline(0, color=GREY, lw=0.8); a1.axvline(0, color=GREY, lw=0.8)
    labels = {0: '0', 1: r'$\frac{\pi}{6}$', 2: r'$\frac{\pi}{4}$', 3: r'$\frac{\pi}{3}$', 4: r'$\frac{\pi}{2}$'}
    pts = [0, np.pi / 6, np.pi / 4, np.pi / 3, np.pi / 2, 2 * np.pi / 3, 3 * np.pi / 4, 5 * np.pi / 6, np.pi,
           7 * np.pi / 6, 5 * np.pi / 4, 4 * np.pi / 3, 3 * np.pi / 2, 5 * np.pi / 3, 7 * np.pi / 4, 11 * np.pi / 6]
    names = ['0', r'$\frac{\pi}{6}$', r'$\frac{\pi}{4}$', r'$\frac{\pi}{3}$', r'$\frac{\pi}{2}$',
             r'$\frac{2\pi}{3}$', r'$\frac{3\pi}{4}$', '', r'$\pi$', r'$\frac{7\pi}{6}$', r'$\frac{5\pi}{4}$',
             r'$\frac{4\pi}{3}$', r'$\frac{3\pi}{2}$', r'$\frac{5\pi}{3}$', r'$\frac{7\pi}{4}$', r'$\frac{11\pi}{6}$']
    for th, nm in zip(pts, names):
        a1.plot([np.cos(th)], [np.sin(th)], 'o', color=TEAL, ms=4, zorder=3)
        if nm:
            a1.text(1.2 * np.cos(th), 1.2 * np.sin(th), nm, ha='center', va='center', fontsize=8.5, color=GREY)
    th = 5 * np.pi / 6
    a1.plot([0, np.cos(th)], [0, np.sin(th)], color=ORANGE, lw=2.2)
    a1.plot([np.cos(th)] * 2, [0, np.sin(th)], color=RED, lw=1.4, ls='--')
    a1.plot([0, np.cos(th)], [np.sin(th)] * 2, color=RED, lw=1.4, ls=':')
    a1.plot([np.cos(th)], [np.sin(th)], 'o', color=ORANGE, ms=6, zorder=4)
    a1.text(-1.55, 0.62, r'$\frac{5\pi}{6}$', color=ORANGE, fontsize=10, ha='center')
    a1.text(-0.62, -0.2, r'$-\frac{\sqrt{3}}{2}$', color=RED, fontsize=9, ha='center')
    a1.text(0.05, 0.56, r'$\frac{1}{2}$', color=RED, fontsize=9)
    a1.set_xlim(-1.75, 1.5); a1.set_ylim(-1.5, 1.5); a1.set_aspect('equal')
    a1.axis('off')
    a1.set_title('Point at $\\theta$ is $(\\cos\\theta,\\ \\sin\\theta)$', fontsize=10)
    x = np.linspace(0, 2 * np.pi, 400)
    a2.plot(x, np.sin(x), color=NAVY)
    a2.axhline(0.5, color=RED, ls='--', lw=1.4)
    for xv in (np.pi / 6, 5 * np.pi / 6):
        a2.plot([xv], [0.5], 'o', color=ORANGE, zorder=4)
        a2.plot([xv, xv], [-1.15, 0.5], color=ORANGE, lw=0.9, ls=':')
    a2.text(np.pi / 6 - 0.1, -0.55, r'$\frac{\pi}{6}$', color=ORANGE, ha='right', fontsize=10)
    a2.text(5 * np.pi / 6 + 0.1, -0.55, r'$\frac{5\pi}{6}$', color=ORANGE, ha='left', fontsize=10)
    a2.text(5.0, 0.58, r'$y=\frac{1}{2}$', color=RED, fontsize=10)
    a2.set_xticks([0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi])
    a2.set_xticklabels(['0', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'])
    a2.set_ylim(-1.15, 1.15); a2.set_xlim(0, 2 * np.pi)
    a2.set_xlabel(r'$x$'); a2.set_ylabel(r'$\sin x$')
    a2.set_title(r'Two solutions of $\sin x=\frac{1}{2}$ in $[0,2\pi)$', fontsize=10)
    return save(fg, 1, 'd2-unit-circle')


@fig
def d3_venn():
    """Venn diagram of A (even numbers) and B (multiples of 3) inside U = {1,...,10}."""
    from matplotlib.patches import Circle, Rectangle
    fg, ax = new_fig(6.0, 3.7)
    ax.add_patch(Rectangle((-3.6, -2.0), 7.2, 4.0, fill=False, ec=GREY, lw=1.4))
    ax.add_patch(Circle((-0.9, 0), 1.7, fc=TEAL, ec=NAVY, alpha=0.30, lw=1.8))
    ax.add_patch(Circle((0.9, 0), 1.7, fc=ORANGE, ec=NAVY, alpha=0.30, lw=1.8))
    ax.text(-1.9, 1.55, r'$A$', color=NAVY, fontsize=14, ha='center')
    ax.text(1.9, 1.55, r'$B$', color=NAVY, fontsize=14, ha='center')
    ax.text(3.45, 1.65, r'$U$', color=GREY, fontsize=13, ha='right')
    ax.text(-1.55, 0.0, '2   4\n8   10', ha='center', va='center', fontsize=12, linespacing=1.6)
    ax.text(0.0, 0.0, '6', ha='center', va='center', fontsize=12)
    ax.text(1.6, 0.0, '3   9', ha='center', va='center', fontsize=12)
    ax.text(-2.85, -1.45, '1   5   7', ha='center', va='center', fontsize=12)
    ax.text(0.0, -2.35, r'$A\cap B=\{6\}$,  $A\cup B=\{2,3,4,6,8,9,10\}$,  $(A\cup B)^c=\{1,5,7\}$',
            ha='center', fontsize=9.5, color=NAVY)
    ax.set_xlim(-3.7, 3.7); ax.set_ylim(-2.7, 2.1); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title('Four regions: in $A$ only, in both, in $B$ only, in neither', pad=2)
    return save(fg, 1, 'd3-venn')


@fig
def d4_series_bases():
    """Partial sums of two geometric series, and the place values that make up 45 in binary."""
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.3), constrained_layout=True,
                                gridspec_kw={'width_ratios': [1.25, 1]})
    N = np.arange(0, 13)
    for r, c, nm in [(1 / 3, NAVY, r'$r=\frac{1}{3}$'), (-1 / 2, TEAL, r'$r=-\frac{1}{2}$')]:
        s = np.cumsum(r ** N)
        a1.plot(N, s, 'o-', color=c, ms=4, lw=1.4)
        a1.axhline(1 / (1 - r), color=c, ls='--', lw=1.0)
        a1.text(12.2, 1 / (1 - r) + (0.05 if r > 0 else -0.14), nm + r'$\ \to\ \frac{1}{1-r}$', color=c,
                fontsize=9.5, ha='right')
    a1.set_xlabel('last exponent $N$'); a1.set_ylabel(r'$S_N=\sum_{n=0}^{N}r^n$')
    a1.set_ylim(0.4, 1.8); a1.set_xlim(-0.3, 12.3)
    a1.set_title('Partial sums settle at $1/(1-r)$', fontsize=10)
    places = [32, 16, 8, 4, 2, 1]; bits = [1, 0, 1, 1, 0, 1]
    for k, (pv, b) in enumerate(zip(places, bits)):
        a2.barh([0], [0.9], left=k, color=TEAL if b else PALE, ec=NAVY, lw=1.0, height=0.55)
        a2.text(k + 0.45, 0, str(b), ha='center', va='center', color='white' if b else GREY, fontsize=12,
                fontweight='bold')
        a2.text(k + 0.45, 0.4, str(pv), ha='center', va='bottom', color=NAVY, fontsize=10)
    a2.text(3.0, -0.62, r'$32+8+4+1=45$', ha='center', va='top', color=NAVY, fontsize=10)
    a2.set_xlim(-0.1, 6.1); a2.set_ylim(-1.1, 1.3); a2.axis('off')
    a2.set_title(r'Binary $101101_2$: place values', fontsize=10)
    return save(fg, 1, 'd4-series-bases')


@fig
def d5_plane():
    """Polar form: multiplying 2e^{i pi/6} by 1.5e^{i pi/3} multiplies lengths and adds angles."""
    from matplotlib.patches import Arc
    fg, ax = new_fig(5.4, 4.4)
    z1 = 2 * np.exp(1j * np.pi / 6); z2 = 1.5 * np.exp(1j * np.pi / 3); w = z1 * z2
    ax.axhline(0, color=GREY, lw=0.8); ax.axvline(0, color=GREY, lw=0.8)
    t = np.linspace(0, np.pi, 200)
    for rad, ls in [(2, ':'), (1.5, ':'), (3, '--')]:
        ax.plot(rad * np.cos(t), rad * np.sin(t), color=LIGHT, lw=1.0, ls=ls)
    def arrow(z, c, lw=2.2):
        ax.annotate('', xy=(z.real, z.imag), xytext=(0, 0),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0), zorder=3)
    arrow(z1, NAVY); arrow(z2, TEAL); arrow(w, ORANGE, 3.0)
    ax.text(z1.real + 0.1, z1.imag - 0.28, r'$z_1=2e^{i\pi/6}$', color=NAVY, fontsize=10)
    ax.text(z2.real + 0.12, z2.imag + 0.02, r'$z_2=\frac{3}{2} e^{i\pi/3}$', color=TEAL, fontsize=10)
    ax.text(w.real + 0.1, w.imag - 0.05, r'$z_1z_2=3e^{i\pi/2}=3i$', color=ORANGE, fontsize=10)
    ax.add_patch(Arc((0, 0), 1.1, 1.1, theta1=0, theta2=30, color=NAVY, lw=1.4))
    ax.add_patch(Arc((0, 0), 0.8, 0.8, theta1=0, theta2=60, color=TEAL, lw=1.4))
    ax.add_patch(Arc((0, 0), 1.5, 1.5, theta1=0, theta2=90, color=ORANGE, lw=1.4))
    ax.text(0.62, 0.12, r'$30^\circ$', color=NAVY, fontsize=8.5)
    ax.text(0.32, 0.46, r'$60^\circ$', color=TEAL, fontsize=8.5)
    ax.text(0.30, 0.95, r'$90^\circ$', color=ORANGE, fontsize=8.5)
    ax.set_xlim(-0.6, 3.6); ax.set_ylim(-0.5, 3.4); ax.set_aspect('equal')
    ax.set_xlabel(r'$\mathrm{Re}$'); ax.set_ylabel(r'$\mathrm{Im}$')
    ax.set_title('Multiplying complex numbers: lengths multiply, angles add', fontsize=10.5)
    return save(fg, 1, 'd5-plane')


@fig
def d5_roots():
    """Fourth roots of -16 on a circle of radius 2; six sixth roots of unity add head to tail to zero."""
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.8, 3.4), constrained_layout=True)
    t = np.linspace(0, 2 * np.pi, 400)
    a1.plot(2 * np.cos(t), 2 * np.sin(t), color=LIGHT, lw=1.2)
    a1.axhline(0, color=GREY, lw=0.8); a1.axvline(0, color=GREY, lw=0.8)
    for k in range(4):
        th = np.pi / 4 + k * np.pi / 2
        a1.plot([0, 2 * np.cos(th)], [0, 2 * np.sin(th)], color=TEAL, lw=1.2)
        a1.plot([2 * np.cos(th)], [2 * np.sin(th)], 'o', color=ORANGE, zorder=4)
    for (x, y, s) in [(1.55, 1.75, r'$\sqrt{2}+\sqrt{2}\,i$'), (-1.55, 1.75, r'$-\sqrt{2}+\sqrt{2}\,i$'),
                      (-1.55, -1.95, r'$-\sqrt{2}-\sqrt{2}\,i$'), (1.55, -1.95, r'$\sqrt{2}-\sqrt{2}\,i$')]:
        a1.text(x, y, s, ha='center', fontsize=8.5, color=NAVY)
    a1.set_xlim(-3.2, 3.2); a1.set_ylim(-2.6, 2.6); a1.set_aspect('equal'); a1.set_xticks([-2, 0, 2]); a1.set_yticks([-2, 0, 2])
    a1.set_title(r'The four roots of $z^4=-16$', fontsize=10)
    pos = 0j
    cols = [NAVY, TEAL, ORANGE, RED, GREY, NAVY]
    for k in range(6):
        step = np.exp(2j * np.pi * k / 6)
        a2.annotate('', xy=((pos + step).real, (pos + step).imag), xytext=(pos.real, pos.imag),
                    arrowprops=dict(arrowstyle='-|>', color=cols[k], lw=2.0, shrinkA=0, shrinkB=0))
        pos = pos + step
    a2.plot([0], [0], 'o', color=NAVY, ms=5, zorder=5)
    a2.text(-0.12, -0.3, 'start = end', fontsize=9, color=NAVY, ha='right')
    a2.text(0.5, -0.27, r'$1$', fontsize=10, color=NAVY, ha='center')
    a2.text(1.62, 0.35, r'$\omega$', fontsize=10, color=TEAL)
    a2.text(1.45, 1.35, r'$\omega^2$', fontsize=10, color=ORANGE)
    a2.text(0.5, 1.82, r'$\omega^3$', fontsize=10, color=RED, ha='center')
    a2.text(-0.78, 1.3, r'$\omega^4$', fontsize=10, color=GREY, ha='center')
    a2.text(-0.62, 0.4, r'$\omega^5$', fontsize=10, color=NAVY, ha='center')
    a2.axis('off')
    a2.set_xlim(-1.6, 2.1); a2.set_ylim(-0.5, 2.1); a2.set_aspect('equal')
    a2.set_title(r'Six sixth roots of $1$ add to $0$', fontsize=10)
    return save(fg, 1, 'd5-roots')


if __name__ == '__main__':
    for f in FIGS:
        print(f())
