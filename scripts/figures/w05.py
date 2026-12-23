"""Figures for Week 5 (Multivariable Calculus). One function per figure, registered with the fig decorator."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

@fig
def d1_slices():
    """Partial derivatives as slopes of the two slice curves of z = 4 - x^2 - y^2/2 through (1, 1)."""
    f = lambda x, y: 4 - x**2 - y**2 / 2
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.0), constrained_layout=True, sharey=True)
    x = np.linspace(-0.2, 2.2, 200)
    a1.plot(x, f(x, 1.0), color=NAVY)
    a1.plot(x, 2.5 - 2 * (x - 1), color=ORANGE, ls='--')
    a1.plot([1], [2.5], 'o', color=RED, zorder=5)
    a1.set_title('Slice $y=1$: slope $f_x=-2$'); a1.set_xlabel('$x$'); a1.set_ylabel('$z$')
    a1.text(1.35, 2.35, 'tangent line', color=ORANGE, fontsize=9.5)
    a1.text(-0.15, 0.6, '$z=f(x,1)$', color=NAVY, fontsize=10)
    y = np.linspace(-0.2, 2.2, 200)
    a2.plot(y, f(1.0, y), color=TEAL)
    a2.plot(y, 2.5 - 1 * (y - 1), color=ORANGE, ls='--')
    a2.plot([1], [2.5], 'o', color=RED, zorder=5)
    a2.set_title('Slice $x=1$: slope $f_y=-1$'); a2.set_xlabel('$y$')
    a2.text(1.35, 2.35, 'tangent line', color=ORANGE, fontsize=9.5)
    a2.text(-0.15, 0.6, '$z=f(1,y)$', color=TEAL, fontsize=10)
    a1.set_ylim(0, 4.2)
    return save(fg, 5, 'd1-slices')

@fig
def d1_tangent_plane():
    """Surface z = 4 - x^2 - y^2/2 and its tangent plane at (1, 1)."""
    f = lambda x, y: 4 - x**2 - y**2 / 2
    L = lambda x, y: 2.5 - 2 * (x - 1) - (y - 1)
    fg = plt.figure(figsize=(6.4, 3.9), constrained_layout=True)
    ax = fg.add_subplot(111, projection='3d', computed_zorder=False)
    g = np.linspace(0.0, 2.0, 28)
    X, Y = np.meshgrid(g, g)
    ax.plot_surface(X, Y, f(X, Y), color=LIGHT, alpha=0.85, linewidth=0.2, edgecolor=PALE, rstride=1, cstride=1, zorder=1)
    h = np.linspace(0.4, 1.6, 6)
    Xp, Yp = np.meshgrid(h, h)
    ax.plot_surface(Xp, Yp, L(Xp, Yp), color=ORANGE, alpha=0.75, linewidth=0, zorder=5)
    ax.scatter([1], [1], [2.5], color=RED, s=30, depthshade=False, zorder=9)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$z$')
    ax.set_zlim(-2.2, 4.2); ax.view_init(elev=28, azim=-62)
    ax.set_title('Near the point of contact the tangent plane hugs the surface')
    return save(fg, 5, 'd1-tangent-plane')

@fig
def d2_gradient_contours():
    """Level curves of f = x^2 + 4y^2 with gradient arrows crossing them at right angles."""
    f = lambda X, Y: X**2 + 4 * Y**2
    fg, ax = new_fig(6.4, 3.9)
    g = np.linspace(-4.4, 4.4, 300); h = np.linspace(-2.4, 2.4, 300)
    X, Y = np.meshgrid(g, h)
    ax.contour(X, Y, f(X, Y), levels=[2, 4, 8, 14, 22, 32], colors=[TEAL], linewidths=1.4)
    for px in (-3.0, -1.5, 0.0, 1.5, 3.0):
        for py in (-1.5, -0.75, 0.0, 0.75, 1.5):
            if (px, py) == (0.0, 0.0):
                continue
            gx, gy = 2 * px, 8 * py
            ax.annotate('', xy=(px + 0.07 * gx, py + 0.07 * gy), xytext=(px, py),
                        arrowprops=dict(arrowstyle='-|>', color=GREY, lw=1.0, shrinkA=0, shrinkB=0))
    p = np.array([2.0, 1.0]); gr = np.array([4.0, 8.0])
    ax.plot(*p, 'o', color=RED, zorder=5)
    ax.annotate('', xy=tuple(p + 0.12 * gr), xytext=tuple(p),
                arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.6, shrinkA=0, shrinkB=0), zorder=4)
    ax.annotate('', xy=(p[0] - 0.8 * 0.8, p[1] + 0.8 * 0.6), xytext=tuple(p),
                arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=2.0, shrinkA=0, shrinkB=0), zorder=4)
    ax.text(2.35, 0.55, r'$\nabla f=(4,8)^\top$', color=ORANGE, fontsize=11, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.text(1.15, 1.62, r'$u$', color=NAVY, fontsize=12)
    ax.set_xlim(-4.4, 4.4); ax.set_ylim(-2.4, 2.4); ax.set_aspect('equal')
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
    ax.set_title('The gradient crosses the level curves at right angles')
    return save(fg, 5, 'd2-gradient-contours')

@fig
def d2_jacobian_map():
    """The squaring map F(s,t) = (s^2 - t^2, 2st) sends a small square to a cell close to the parallelogram given by J."""
    F = lambda S, T: (S**2 - T**2, 2 * S * T)
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.6), constrained_layout=True)
    tt = np.linspace(0, 2, 100)
    for k in np.arange(0, 2.01, 0.5):
        a1.plot(np.full_like(tt, k), tt, color=LIGHT, lw=1.0); a1.plot(tt, np.full_like(tt, k), color=LIGHT, lw=1.0)
        a2.plot(*F(np.full_like(tt, k), tt), color=LIGHT, lw=1.0); a2.plot(*F(tt, np.full_like(tt, k)), color=LIGHT, lw=1.0)
    h = 0.4
    sq = np.array([[1, 1], [1 + h, 1], [1 + h, 1 + h], [1, 1 + h], [1, 1]])
    a1.fill(sq[:, 0], sq[:, 1], color=ORANGE, alpha=0.6)
    edge = lambda p, q: np.array([p + (q - p) * w for w in np.linspace(0, 1, 40)])
    img = np.vstack([np.array(F(*edge(sq[i], sq[i + 1]).T)).T for i in range(4)])
    a2.fill(img[:, 0], img[:, 1], color=ORANGE, alpha=0.6)
    J = np.array([[2.0, -2.0], [2.0, 2.0]]); p0 = np.array(F(1.0, 1.0))
    par = np.array([p0, p0 + J @ [h, 0], p0 + J @ [h, h], p0 + J @ [0, h], p0])
    a2.plot(par[:, 0], par[:, 1], color=NAVY, ls='--', lw=1.6)
    a2.plot(*p0, 'o', color=RED, zorder=5); a1.plot(1, 1, 'o', color=RED, zorder=5)
    a1.set_title('$(s,t)$ plane'); a1.set_xlabel('$s$'); a1.set_ylabel('$t$')
    a2.set_title('image $(x,y)=F(s,t)$'); a2.set_xlabel('$x$'); a2.set_ylabel('$y$')
    a1.set_aspect('equal'); a2.set_aspect('equal')
    a2.text(-3.9, 7.1, 'dashed: the parallelogram\n$J$ predicts', color=NAVY, fontsize=9)
    return save(fg, 5, 'd2-jacobian-map')

@fig
def d3_quadratic_forms():
    """Contours of three quadratic functions: bowl, saddle and trough, with the eigenvector directions of the Hessian."""
    cases = [
        ('Bowl: $\\lambda=6,\\ 2$', lambda X, Y: 2 * X**2 + 2 * X * Y + 2 * Y**2, [2, 4, 8, 14, 22], (6, 2)),
        ('Saddle: $\\lambda=6,\\ -2$', lambda X, Y: X**2 + 4 * X * Y + Y**2, [-6, -3, 0, 3, 6, 12], (6, -2)),
        ('Trough: $\\lambda=4,\\ 0$', lambda X, Y: (X - Y)**2, [0.5, 2, 4.5, 8], (4, 0)),
    ]
    fg, axs = plt.subplots(1, 3, figsize=(6.4, 2.9), constrained_layout=True, sharex=True, sharey=True)
    g = np.linspace(-2.2, 2.2, 300)
    X, Y = np.meshgrid(g, g)
    e1, e2 = np.array([1, 1]) / np.sqrt(2), np.array([1, -1]) / np.sqrt(2)
    for ax, (title, fn, levels, lam) in zip(axs, cases):
        Z = fn(X, Y)
        pos = [l for l in levels if l > 0]; neg = [l for l in levels if l < 0]
        ax.contour(X, Y, Z, levels=pos, colors=[TEAL], linewidths=1.2)
        if neg:
            ax.contour(X, Y, Z, levels=neg, colors=[RED], linewidths=1.2)
        if 0 in levels:
            ax.contour(X, Y, Z, levels=[0], colors=[ORANGE], linewidths=1.8)
        v1, v2 = (e1, e2) if lam[0] != 4 else (e2, e1)
        for v, col in ((v1, NAVY), (v2, GREY)):
            ax.annotate('', xy=tuple(1.6 * v), xytext=tuple(-1.6 * v),
                        arrowprops=dict(arrowstyle='<|-|>', color=col, lw=1.3, shrinkA=0, shrinkB=0))
        ax.plot(0, 0, 'o', color=NAVY, ms=4, zorder=5)
        ax.set_title(title, fontsize=9.5); ax.set_aspect('equal'); ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2)
        ax.set_xlabel('$x$')
    axs[0].set_ylabel('$y$')
    return save(fg, 5, 'd3-quadratic-forms')

@fig
def d3_least_squares():
    """Contours of g(x) = |Ax - b|^2 for a three-point line fit, with the gradient at the origin and the minimiser."""
    A = np.array([[1.0, 1], [1, 2], [1, 3]]); b = np.array([1.0, 3, 2])
    g = lambda p: ((A @ p - b)**2).sum()
    xs = np.linspace(-1.2, 3.2, 300); ys = np.linspace(-0.8, 2.2, 300)
    X, Y = np.meshgrid(xs, ys)
    Z = np.array([[g(np.array([a, c])) for a in xs] for c in ys])
    fg, ax = new_fig(6.4, 3.7)
    ax.contour(X, Y, Z, levels=[1.5 + k for k in (0.5, 2, 5, 9, 14, 20)], colors=[TEAL], linewidths=1.3)
    xh = np.linalg.solve(A.T @ A, A.T @ b)
    gr = 2 * A.T @ (A @ np.zeros(2) - b)
    ax.plot(0, 0, 'o', color=RED, zorder=5); ax.plot(*xh, '*', color=NAVY, ms=12, zorder=5)
    ax.annotate('', xy=tuple(-0.05 * gr), xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.4, shrinkA=0, shrinkB=0))
    ax.plot([0, xh[0]], [0, xh[1]], color=NAVY, ls='--', lw=1.4)
    ax.text(0.12, -0.42, r'start $x_0=(0,0)$', color=RED, fontsize=9.5, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.text(1.12, 0.38, r'$\hat x=(1,\frac{1}{2})$', color=NAVY, fontsize=10, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.text(0.68, 1.3, r'$-\nabla g(x_0)$', color=ORANGE, fontsize=10, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.set_xlim(-1.2, 3.2); ax.set_ylim(-0.8, 2.2)
    ax.set_xlabel('$x_1$ (intercept)'); ax.set_ylabel('$x_2$ (slope)')
    ax.set_title('The loss of a line fit is a bowl; its gradient vanishes at the fit')
    return save(fg, 5, 'd3-least-squares')

@fig
def d4_regions():
    """The triangle 0 <= x <= y <= 1 sliced in two orders for the integral of exp(y^2)."""
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.0), constrained_layout=True, sharey=True)
    tri = np.array([[0, 0], [0, 1], [1, 1], [0, 0]])
    for ax in (a1, a2):
        ax.fill(tri[:, 0], tri[:, 1], color=PALE, zorder=1)
        ax.plot(tri[:, 0], tri[:, 1], color=NAVY, lw=1.8, zorder=3)
        ax.set_xlim(-0.12, 1.15); ax.set_ylim(-0.12, 1.15); ax.set_aspect('equal')
        ax.set_xlabel('$x$')
    for xv in np.linspace(0.1, 0.9, 9):
        a1.plot([xv, xv], [xv, 1], color=TEAL, lw=2.2, zorder=2)
    for yv in np.linspace(0.1, 0.9, 9):
        a2.plot([0, yv], [yv, yv], color=ORANGE, lw=2.2, zorder=2)
    a1.set_ylabel('$y$')
    a1.set_title('Slices at fixed $x$: $y$ from $x$ to $1$', fontsize=9.5)
    a2.set_title('Slices at fixed $y$: $x$ from $0$ to $y$', fontsize=9.5)
    a1.text(0.55, 0.2, 'inner integral of\n$e^{y^2}$: no formula', fontsize=8.5, color=RED)
    a2.text(0.55, 0.2, 'inner integral of\n$e^{y^2}$ over $x$:\njust $y\\,e^{y^2}$', fontsize=8.5, color=TEAL)
    return save(fg, 5, 'd4-regions')

@fig
def d4_polar_cell():
    """Two polar cells with the same dr and d(theta) but different radius have different areas."""
    fg, ax = new_fig(6.4, 3.6)
    th = np.linspace(0, np.pi / 2, 200)
    for rr in (1, 2, 3):
        ax.plot(rr * np.cos(th), rr * np.sin(th), color=LIGHT, lw=1.0)
    for ang in np.linspace(0, np.pi / 2, 7):
        ax.plot([0, 3.2 * np.cos(ang)], [0, 3.2 * np.sin(ang)], color=LIGHT, lw=1.0)
    t1, t2 = 0.45, 0.85
    for (r1, r2, col) in ((1.0, 1.4, ORANGE), (2.4, 2.8, TEAL)):
        tt = np.linspace(t1, t2, 60)
        xs = np.concatenate([r1 * np.cos(tt), r2 * np.cos(tt[::-1])]); ys = np.concatenate([r1 * np.sin(tt), r2 * np.sin(tt[::-1])])
        ax.fill(xs, ys, color=col, alpha=0.8, zorder=3)
    ax.text(0.82, 1.25, 'area $0.192$', color=ORANGE, fontsize=9.5)
    ax.text(1.65, 2.72, 'area $0.416$', color=TEAL, fontsize=9.5)
    ax.text(1.3, 0.3, 'both cells: $\\Delta r=0.4$, $\\Delta\\theta=0.4$', fontsize=9, color=GREY, bbox=dict(fc='white', ec='none', pad=1.5))
    ax.set_xlim(-0.1, 3.4); ax.set_ylim(-0.1, 3.3); ax.set_aspect('equal')
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
    ax.set_title('Equal steps in $r$ and $\\theta$ cover more area farther out')
    return save(fg, 5, 'd4-polar-cell')

@fig
def d5_linear_map():
    """A linear change of variables: the grid of the (u, v) rectangle and its image, with one unit cell and its image of area 1/3."""
    T = lambda U, V: ((U + 2 * V) / 3, (U - V) / 3)
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.3), constrained_layout=True)
    a1.fill([0, 4, 4, 0, 0], [0, 0, 3, 3, 0], color=PALE, zorder=1)
    a2.fill(*T(np.array([0, 4, 4, 0, 0.]), np.array([0, 0, 3, 3, 0.])), color=PALE, zorder=1)
    s = np.linspace(0, 1, 2)
    for k in range(5):
        a1.plot([k, k], [0, 3], color=TEAL, lw=1.0, zorder=2); a2.plot(*T(k + 0 * s, 3 * s), color=TEAL, lw=1.0, zorder=2)
    for k in range(4):
        a1.plot([0, 4], [k, k], color=NAVY, lw=1.0, zorder=2); a2.plot(*T(4 * s, k + 0 * s), color=NAVY, lw=1.0, zorder=2)
    cu, cv = np.array([1, 2, 2, 1, 1.]), np.array([1, 1, 2, 2, 1.])
    a1.fill(cu, cv, color=ORANGE, alpha=0.85, zorder=3); a2.fill(*T(cu, cv), color=ORANGE, alpha=0.85, zorder=3)
    a1.text(1.12, 1.4, 'area $1$', fontsize=9.5, color=NAVY, zorder=4)
    a2.annotate('area $\\frac{1}{3}$', xy=(1.62, 0.02), xytext=(2.3, -0.75), fontsize=9.5, color=NAVY,
                arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))
    a1.set_title('$(u,v)$: the rectangle $[0,4]\\times[0,3]$'); a1.set_xlabel('$u$'); a1.set_ylabel('$v$')
    a2.set_title('$(x,y)$: the image region $D$'); a2.set_xlabel('$x$'); a2.set_ylabel('$y$')
    a1.set_xlim(-0.4, 4.4); a1.set_ylim(-0.4, 3.4); a2.set_xlim(-0.4, 3.7); a2.set_ylim(-1.3, 1.6)
    a1.set_aspect('equal'); a2.set_aspect('equal')
    return save(fg, 5, 'd5-linear-map')

@fig
def d5_gaussian_squeeze():
    """Disk, square, larger disk for the Gaussian integral, and the squeeze pi(1-e^{-a^2}) <= I(a)^2 <= pi(1-e^{-2a^2})."""
    from math import erf
    fg, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 3.2), constrained_layout=True)
    g = np.linspace(-1.8, 1.8, 300)
    X, Y = np.meshgrid(g, g)
    a1.contour(X, Y, np.exp(-(X**2 + Y**2)), levels=[0.1, 0.3, 0.5, 0.7, 0.9], colors=[LIGHT], linewidths=1.0)
    th = np.linspace(0, 2 * np.pi, 300)
    a1.plot(np.cos(th), np.sin(th), color=NAVY, lw=1.8)
    a1.plot(np.sqrt(2) * np.cos(th), np.sqrt(2) * np.sin(th), color=NAVY, lw=1.8, ls='--')
    a1.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color=ORANGE, lw=2.2)
    a1.text(-0.45, 0.25, 'radius $a$', fontsize=9, color=NAVY)
    a1.text(-0.62, 1.12, 'square $[-a,a]^2$', fontsize=9, color=ORANGE, bbox=dict(fc='white', ec='none', pad=1))
    a1.text(0.55, -1.62, 'radius $a\\sqrt{2}$', fontsize=9, color=NAVY, bbox=dict(fc='white', ec='none', pad=1))
    a1.set_xlim(-1.8, 1.8); a1.set_ylim(-1.8, 1.8); a1.set_aspect('equal')
    a1.set_xlabel('$x$'); a1.set_ylabel('$y$'); a1.set_title('Disk inside square inside disk ($a=1$)', fontsize=9.5)
    a = np.linspace(0.01, 2.5, 250)
    I2 = np.array([np.pi * erf(q)**2 for q in a])
    a2.plot(a, np.pi * (1 - np.exp(-2 * a**2)), color=NAVY, ls='--', label='$\\pi(1-e^{-2a^2})$, larger disk')
    a2.plot(a, I2, color=ORANGE, label='$I(a)^2$, square')
    a2.plot(a, np.pi * (1 - np.exp(-a**2)), color=NAVY, label='$\\pi(1-e^{-a^2})$, disk')
    a2.axhline(np.pi, color=GREY, lw=1.0, ls=':')
    a2.text(0.05, np.pi + 0.08, '$\\pi$', color=GREY, fontsize=10)
    a2.set_xlim(0, 2.5); a2.set_ylim(0, 3.6); a2.set_xlabel('$a$')
    a2.set_title('All three tend to $\\pi$', fontsize=9.5); a2.legend(fontsize=8, loc='lower right')
    return save(fg, 5, 'd5-gaussian-squeeze')

if __name__ == '__main__':
    for f in FIGS:
        print(f())
