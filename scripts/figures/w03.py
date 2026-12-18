"""Figures for Week 3 (Linear Algebra II). Add one function per figure, decorated with the fig decorator."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

@fig
def d1_projection():
    """Orthogonal projection of b onto the line through a."""
    a = np.array([4.0, 1.0]); b = np.array([2.0, 3.0])
    p = (a @ b) / (a @ a) * a
    fg, ax = new_fig(6.4, 3.7)
    t = np.array([-0.5, 4.9]) / 4.0
    ax.plot(t * a[0], t * a[1], color=LIGHT, lw=5, solid_capstyle='round', zorder=1)
    def arrow(v, c, lw=2.2):
        ax.annotate('', xy=tuple(v), xytext=(0, 0),
                    arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0), zorder=3)
    arrow(a, NAVY, 1.8); arrow(b, TEAL); arrow(p, ORANGE, 3.0)
    ax.plot([p[0], b[0]], [p[1], b[1]], color=RED, lw=2.2, ls='--', zorder=2)
    u = a / np.linalg.norm(a); n = np.array([-u[1], u[0]]); s = 0.2
    ax.plot([p[0] - s * u[0], p[0] + s * (n[0] - u[0]), p[0] + s * n[0]],
            [p[1] - s * u[1], p[1] + s * (n[1] - u[1]), p[1] + s * n[1]], color=GREY, lw=1.4)
    ax.text(a[0] + 0.1, a[1] + 0.12, r'$a$', color=NAVY, fontsize=13)
    ax.text(b[0] - 0.08, b[1] + 0.15, r'$b$', color=TEAL, fontsize=13)
    ax.text(p[0] - 0.55, p[1] - 0.5, r'$p=\hat{x}\,a$', color=ORANGE, fontsize=12)
    ax.text(p[0] - 0.95, (p[1] + b[1]) / 2 + 0.05, r'$e=b-p$', color=RED, fontsize=12)
    ax.text(-0.45, -0.42, 'the line through $a$', color=GREY, fontsize=9.5)
    ax.set_xlim(-0.6, 5.1); ax.set_ylim(-0.7, 3.6); ax.set_aspect('equal')
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
    ax.set_title('The closest point on the line leaves an error perpendicular to it')
    return save(fg, 3, 'd1-projection')


def arrow(ax, v, c, lw=2.0, origin=(0, 0), z=3):
    ax.annotate('', xy=(origin[0] + v[0], origin[1] + v[1]), xytext=origin,
                arrowprops=dict(arrowstyle='-|>', color=c, lw=lw, shrinkA=0, shrinkB=0), zorder=z)

@fig
def d2_least_squares():
    """Line fit to four points: the least-squares line and a competitor, with vertical residuals."""
    t = np.array([0.0, 1.0, 2.0, 3.0]); y = np.array([1.0, 3.0, 4.0, 8.0])
    A = np.column_stack([np.ones(4), t])
    C, D = np.linalg.solve(A.T @ A, A.T @ y)
    p = A @ np.array([C, D]); e = y - p
    q = 1 + 2 * t                              # competitor line y = 1 + 2t
    fg, ax = new_fig(6.4, 3.7)
    tt = np.linspace(-0.3, 3.3, 10)
    ax.plot(tt, 1 + 2 * tt, color=GREY, lw=1.6, ls='--', zorder=1, label='competitor $y=1+2t$: sum of squares %.1f' % np.sum((y - q) ** 2))
    ax.plot(tt, C + D * tt, color=NAVY, lw=2.4, zorder=2, label='least squares $y=%.1f+%.1ft$: sum of squares %.1f' % (C, D, e @ e))
    for ti, yi, pi in zip(t, y, p):
        ax.plot([ti, ti], [pi, yi], color=RED, lw=2.0, zorder=3)
    ax.plot(t, y, 'o', color=ORANGE, ms=8, zorder=4)
    ax.plot(t, p, 'o', color=NAVY, ms=5, zorder=4)
    ax.text(2.07, 3.7, r'$e_3$', color=RED, fontsize=11)
    ax.text(-0.3, 2.0, r'data $b$', color=ORANGE, fontsize=10)
    ax.text(0.07, 0.35, r'fitted $p=A\hat{x}$', color=NAVY, fontsize=10)
    ax.set_xlim(-0.4, 3.5); ax.set_ylim(-0.6, 9.6)
    ax.set_xlabel('$t$'); ax.set_ylabel('$y$')
    ax.set_title('Least squares makes the vertical errors as small as possible together')
    ax.legend(loc='upper left', fontsize=8.5)
    return save(fg, 3, 'd2-least-squares')

@fig
def d3_gram_schmidt():
    """Gram-Schmidt in the plane: subtract the projection onto q1, then normalise."""
    a1 = np.array([3.0, 1.0]); a2 = np.array([1.0, 2.0])
    q1 = a1 / np.linalg.norm(a1)
    r12 = q1 @ a2; pr = r12 * q1; rem = a2 - pr; q2 = rem / np.linalg.norm(rem)
    fg, ax = new_fig(6.4, 3.8)
    arrow(ax, a1, NAVY, 1.8); arrow(ax, a2, TEAL, 1.8)
    arrow(ax, q1, ORANGE, 3.0); arrow(ax, q2, ORANGE, 3.0)
    ax.plot([pr[0], a2[0]], [pr[1], a2[1]], color=RED, lw=2.2, ls='--', zorder=2)
    ax.plot([0, pr[0]], [0, pr[1]], color=LIGHT, lw=5, solid_capstyle='round', zorder=1)
    s = 0.17; u = q1; n = q2
    ax.plot([pr[0] - s * u[0], pr[0] + s * (n[0] - u[0]), pr[0] + s * n[0]],
            [pr[1] - s * u[1], pr[1] + s * (n[1] - u[1]), pr[1] + s * n[1]], color=GREY, lw=1.4)
    ax.text(a1[0] + 0.08, a1[1] - 0.05, r'$a_1$', color=NAVY, fontsize=13)
    ax.text(a2[0] + 0.05, a2[1] + 0.12, r'$a_2$', color=TEAL, fontsize=13)
    ax.text(q1[0] + 0.05, q1[1] - 0.3, r'$q_1$', color=ORANGE, fontsize=13)
    ax.text(q2[0] - 0.33, q2[1] + 0.05, r'$q_2$', color=ORANGE, fontsize=13)
    ax.text(pr[0] + 0.02, pr[1] - 0.42, r'$(q_1\cdot a_2)\,q_1$', color=GREY, fontsize=10)
    ax.text(0.0, 1.62, r"$a_2'=a_2-(q_1\cdot a_2)q_1$", color=RED, fontsize=10)
    ax.set_xlim(-1.2, 3.6); ax.set_ylim(-0.7, 2.7); ax.set_aspect('equal')
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
    ax.set_title('Gram-Schmidt: remove the part along $q_1$, then scale to length 1')
    return save(fg, 3, 'd3-gram-schmidt')

@fig
def d4_eigen():
    """Left: a matrix maps the unit circle to an ellipse and keeps two directions. Right: a spiral from complex eigenvalues."""
    A = np.array([[4.0, 1.0], [2.0, 3.0]])
    W = np.array([[0.6, -0.5], [0.5, 0.6]])
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.4, 3.4), constrained_layout=True)
    th = np.linspace(0, 2 * np.pi, 200)
    c = np.vstack([np.cos(th), np.sin(th)]); im = A @ c
    ax.plot(c[0], c[1], color=LIGHT, lw=2.0)
    ax.plot(im[0], im[1], color=NAVY, lw=2.0)
    for v, col, name in [(np.array([1.0, 1.0]), ORANGE, r'$\lambda=5$'), (np.array([1.0, -2.0]), TEAL, r'$\lambda=2$')]:
        u = v / np.linalg.norm(v)
        ax.plot([-6.2 * u[0], 6.2 * u[0]], [-6.2 * u[1], 6.2 * u[1]], color=col, lw=1.2, ls='--', zorder=1)
        ax.plot(*u, 'o', color=col, ms=5, zorder=4)
        lam = (A @ u)[0] / u[0]
        ax.plot(*(A @ u), 'o', color=col, ms=7, zorder=4)
        ax.text(*((2.5, 4.5) if col == ORANGE else (1.4, -2.0)), name, color=col, fontsize=10)
    ax.set_aspect('equal'); ax.set_xlim(-6.5, 6.5); ax.set_ylim(-4.5, 6.2)
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
    ax.set_title('Real eigenvalues', fontsize=10)
    ax.text(-6.2, -4.2, 'circle (light), image (dark)', color=GREY, fontsize=8)
    x = np.array([4.0, 0.0]); pts = [x]
    for _ in range(12):
        x = W @ x; pts.append(x)
    pts = np.array(pts)
    bx.plot(pts[:, 0], pts[:, 1], '-', color=LIGHT, lw=1.4, zorder=1)
    bx.plot(pts[:, 0], pts[:, 1], 'o', color=NAVY, ms=4.5, zorder=3)
    bx.plot(*pts[0], 'o', color=ORANGE, ms=7, zorder=4)
    bx.text(pts[0, 0] - 0.1, pts[0, 1] - 0.62, r'$x_0$', color=ORANGE, fontsize=10)
    bx.text(pts[1, 0] + 0.1, pts[1, 1] + 0.05, r'$x_1$', color=NAVY, fontsize=10)
    bx.text(-3.3, -2.9, r'$\lambda=0.6\pm0.5i$, $|\lambda|\approx0.78$', color=GREY, fontsize=8.5)
    bx.set_aspect('equal'); bx.set_xlim(-3.6, 4.8); bx.set_ylim(-3.4, 3.4)
    bx.set_xlabel('$x_1$'); bx.set_ylabel('$x_2$')
    bx.set_title('Complex eigenvalues', fontsize=10)
    return save(fg, 3, 'd4-eigen')

@fig
def d5_svd():
    """The SVD as geometry: A sends the orthonormal v1, v2 to sigma1 u1 and sigma2 u2."""
    A = np.array([[2.0, 2.0], [-1.0, 1.0]])
    s = np.array([2 * np.sqrt(2), np.sqrt(2)])
    Vt = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2)
    U = np.array([[1.0, 0.0], [0.0, -1.0]])
    fg, (ax, bx) = plt.subplots(1, 2, figsize=(6.4, 3.2), constrained_layout=True)
    th = np.linspace(0, 2 * np.pi, 200)
    c = np.vstack([np.cos(th), np.sin(th)]); im = A @ c
    ax.plot(c[0], c[1], color=NAVY, lw=2.0)
    bx.plot(im[0], im[1], color=NAVY, lw=2.0)
    for i, col in enumerate([ORANGE, TEAL]):
        v = Vt[i]; arrow(ax, v, col, 2.4)
        w = A @ v; arrow(bx, w, col, 2.4)
        assert np.allclose(w, s[i] * U[:, i])
    ax.text(0.72, 0.78, r'$v_1$', color=ORANGE, fontsize=12)
    ax.text(0.78, -0.95, r'$v_2$', color=TEAL, fontsize=12)
    bx.text(0.9, 0.18, r'$\sigma_1u_1$', color=ORANGE, fontsize=11)
    bx.text(0.18, -0.85, r'$\sigma_2u_2$', color=TEAL, fontsize=11)
    ax.set_aspect('equal'); bx.set_aspect('equal')
    ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6); bx.set_xlim(-3.4, 3.4); bx.set_ylim(-2.0, 2.0)
    ax.set_title('Unit circle', fontsize=10); bx.set_title('Image: an ellipse', fontsize=10)
    for a_ in (ax, bx): a_.set_xlabel('$x_1$'); a_.set_ylabel('$x_2$')
    return save(fg, 3, 'd5-svd')

def lowrank_image(n=48):
    """A deterministic test matrix: smooth structure plus a little noise."""
    x = np.linspace(-1, 1, n); X, Y = np.meshgrid(x, x)
    M = np.exp(-4 * (X ** 2 + Y ** 2)) + 0.6 * np.cos(3 * X) * np.sin(2 * Y) + 0.4 * (np.abs(X + 0.3) < 0.25) * np.ones_like(Y)
    M = M + 0.05 * np.random.default_rng(7).standard_normal((n, n))
    return M

@fig
def d5_lowrank():
    """Truncated SVD of a test matrix: approximations of rank 1, 3, 8 and the singular values."""
    M = lowrank_image()
    U, s, Vt = np.linalg.svd(M)
    fg = plt.figure(figsize=(6.4, 4.6), constrained_layout=True)
    gs = fg.add_gridspec(2, 4, height_ratios=[1, 1.0])
    ks = [None, 1, 3, 8]
    for j, k in enumerate(ks):
        ax = fg.add_subplot(gs[0, j])
        Mk = M if k is None else (U[:, :k] * s[:k]) @ Vt[:k]
        ax.imshow(Mk, cmap='gray_r', vmin=M.min(), vmax=M.max())
        ax.grid(False); ax.set_xticks([]); ax.set_yticks([])
        for sp_ in ax.spines.values(): sp_.set_visible(True)
        if k is None: ax.set_title('original', fontsize=9)
        else: ax.set_title('rank %d: error %.0f%%' % (k, 100 * np.sqrt(np.sum(s[k:] ** 2) / np.sum(s ** 2))), fontsize=9)
    bx = fg.add_subplot(gs[1, :])
    idx = np.arange(1, len(s) + 1)
    bx.semilogy(idx, s, 'o-', color=NAVY, ms=4, lw=1.4)
    for k, col in [(1, ORANGE), (3, TEAL), (8, RED)]:
        bx.plot(k, s[k - 1], 'o', color=col, ms=9, mfc='none', mew=2)
    bx.set_xlabel('index $i$'); bx.set_ylabel(r'singular value $\sigma_i$')
    bx.set_title('Three singular values stand out; the rest is noise', fontsize=10)
    return save(fg, 3, 'd5-lowrank')

@fig
def d5_conditioning():
    """Two nearly parallel lines: a tiny shift of one line moves the intersection a long way."""
    x1 = np.linspace(-0.6, 2.1, 50)
    fg, ax = new_fig(6.4, 3.7)
    ax.plot(x1, 2 - x1, color=NAVY, lw=2.0, label=r'$x_1+x_2=2$')
    ax.plot(x1, (2.01 - x1) / 1.01, color=ORANGE, lw=2.0, label=r'$x_1+1.01x_2=2.01$')
    ax.plot(x1, (2.02 - x1) / 1.01, color=TEAL, lw=2.0, ls='--', label=r'$x_1+1.01x_2=2.02$')
    ax.plot(1, 1, 'o', color=ORANGE, ms=8, zorder=4); ax.plot(0, 2, 'o', color=TEAL, ms=8, zorder=4)
    ax.text(1.1, 1.22, r'$(1,1)$', color=ORANGE, fontsize=11)
    ax.text(0.08, 2.12, r'$(0,2)$', color=TEAL, fontsize=11)
    ax.set_xlim(-0.6, 2.1); ax.set_ylim(0.0, 2.7)
    ax.set_xlabel('$x_1$'); ax.set_ylabel('$x_2$')
    ax.set_title('Right-hand side changes by 0.4%; the solution moves by 100%')
    ax.legend(loc='upper right', fontsize=9)
    return save(fg, 3, 'd5-conditioning')

if __name__ == '__main__':
    for f in FIGS:
        print(f())
