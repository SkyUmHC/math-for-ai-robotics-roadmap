"""Figures for Week 11 (Optimization), Days 1 to 3. The data come from the same formulas that
scripts/verify/w11.py checks."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save

FIGS = []
def fig(f):
    FIGS.append(f)
    return f


def gd_path(H, x0, eta, n):
    """Gradient descent on x^T H x / 2."""
    x = np.array(x0, float); out = [x.copy()]
    for _ in range(n):
        x = x - eta * (H @ x); out.append(x.copy())
    return np.array(out)


def momentum_path(H, x0, eta, beta, n):
    """v = beta v + H x, x = x - eta v, from v = 0."""
    x = np.array(x0, float); v = np.zeros_like(x); out = [x.copy()]
    for _ in range(n):
        v = beta * v + H @ x; x = x - eta * v; out.append(x.copy())
    return np.array(out)


def ellipse_contours(ax, lam, levels, xlim, ylim):
    X, Y = np.meshgrid(np.linspace(*xlim, 400), np.linspace(*ylim, 400))
    Z = 0.5 * (lam[0] * X**2 + lam[1] * Y**2)
    ax.contour(X, Y, Z, levels=levels, colors=LIGHT, linewidths=1.0)


# ---------------------------------------------------------------- Day 1
@fig
def d1_rate():
    """The contraction factor against the step size, and error curves on a log axis."""
    lam = np.array([1.0, 9.0]); H = np.diag(lam)
    fg, (a, b) = new_fig(6.4, 3.4, ncols=2)
    eta = np.linspace(0, 0.25, 500)
    f1, f2 = np.abs(1 - eta * lam[0]), np.abs(1 - eta * lam[1])
    a.plot(eta, f1, color=TEAL, ls='--', lw=1.4, label=r'$|1-\eta\lambda_{\min}|$')
    a.plot(eta, f2, color=ORANGE, ls='--', lw=1.4, label=r'$|1-\eta\lambda_{\max}|$')
    a.plot(eta, np.maximum(f1, f2), color=NAVY, lw=2.4, label=r'$\rho(\eta)$')
    a.axhline(1, color=RED, lw=1); a.axvline(0.2, color=GREY, lw=0.8)
    a.plot(0.2, 0.8, 'o', color=NAVY, ms=6)
    a.annotate(r'best: $\eta=0.2$' '\n' r'rate $0.8$', (0.2, 0.8), (0.145, 0.1), color=NAVY, fontsize=8.5,
               arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))
    a.annotate('diverges', (0.235, 1.0), (0.172, 1.13), color=RED, fontsize=8.5)
    a.set_xlabel(r'step size $\eta$'); a.set_ylabel('contraction factor'); a.set_ylim(0, 1.3)
    a.set_title('Rate against step size', fontsize=10); a.legend(fontsize=7.5, loc='upper left')
    k = np.arange(0, 41)
    for et, c, lab in [(0.05, TEAL, '0.05'), (0.2, ORANGE, '0.2'), (0.23, RED, '0.23')]:
        p = gd_path(H, (4, 1), et, 40)
        b.semilogy(k, np.linalg.norm(p, axis=1), color=c, label=r'$\eta=%s$' % lab)
    b.set_xlabel('step $k$'); b.set_ylabel(r'$\Vert e_k\Vert$'); b.set_title('Error on a log axis', fontsize=10)
    b.legend(fontsize=8, loc='lower left'); b.set_ylim(1e-4, 1e2)
    return save(fg, 11, 'd1-rate')


@fig
def d1_paths():
    """Gradient descent on f = (x^2 + 9 y^2)/2 with two step sizes."""
    H = np.diag([1.0, 9.0]); x0 = (4.0, 1.0)
    fg, ax = new_fig(6.4, 3.5)
    ellipse_contours(ax, (1, 9), [0.1, 0.5, 1.5, 3, 5, 8, 11], (-0.6, 4.6), (-1.35, 1.35))
    for eta, c, lab in [(0.05, TEAL, r'$\eta=0.05$, rate $0.95$'), (0.2, ORANGE, r'$\eta=0.2$, rate $0.8$')]:
        p = gd_path(H, x0, eta, 14)
        ax.plot(p[:, 0], p[:, 1], '-o', color=c, ms=3.5, lw=1.4, label=lab)
    ax.plot(*x0, 's', color=NAVY, ms=6); ax.plot(0, 0, '*', color=RED, ms=11)
    ax.annotate('start', x0, (3.55, 1.12), color=NAVY, fontsize=9)
    ax.annotate('minimiser', (0, 0), (0.2, -0.55), color=RED, fontsize=9)
    ax.set_xlim(-0.6, 4.6); ax.set_ylim(-1.35, 1.35); ax.set_aspect('equal')
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.legend(loc='lower right', fontsize=8.5)
    ax.set_title('The best step zigzags, but gets closer')
    return save(fg, 11, 'd1-paths')


# ---------------------------------------------------------------- Day 2
@fig
def d2_modulus():
    """Largest root modulus of r^2 - (1 + beta - eta*lambda) r + beta, against eta*lambda."""
    fg, ax = new_fig(6.4, 3.4)
    s = np.linspace(0, 4.2, 800)
    for beta, c in [(0.0, GREY), (0.36, ORANGE), (0.81, NAVY)]:
        r = np.array([np.abs(np.roots([1, -(1 + beta - t), beta])).max() for t in s])
        ax.plot(s, r, color=c, label=r'$\beta=%g$' % beta)
        if beta > 0:
            lo, hi = (1 - np.sqrt(beta))**2, (1 + np.sqrt(beta))**2
            ax.plot([lo, hi], [np.sqrt(beta)] * 2, '|', color=c, ms=12, mew=2)
    ax.axhline(1, color=RED, lw=1, label='modulus 1: stability limit')
    ax.set_ylim(0, 1.35); ax.set_xlim(0, 4.2)
    ax.annotate(r'flat floor at $\sqrt{\beta}$', (1.0, 0.6), (1.35, 0.30), color=ORANGE, fontsize=9,
                arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))
    ax.set_xlabel(r'$\eta\lambda$ (step size times curvature)'); ax.set_ylabel('largest root modulus')
    ax.set_title('Momentum flattens the rate over a range of curvatures')
    ax.legend(loc='lower right', fontsize=8.5)
    return save(fg, 11, 'd2-modulus')


@fig
def d2_paths():
    """Gradient descent and momentum on f = (x^2 + 16 y^2)/2."""
    H = np.diag([1.0, 16.0]); x0 = (12.0, 1.0)
    fg, ax = new_fig(6.4, 3.0)
    ellipse_contours(ax, (1, 16), [0.5, 3, 8, 20, 40, 72], (-3, 13.5), (-3.2, 3.2))
    g = gd_path(H, x0, 2 / 17, 24)
    m = momentum_path(H, x0, 0.16, 0.36, 24)
    ax.plot(g[:, 0], g[:, 1], '-o', color=TEAL, ms=3, lw=1.3, label=r'gradient descent, rate $15/17\approx0.88$')
    ax.plot(m[:, 0], m[:, 1], '-o', color=ORANGE, ms=3, lw=1.3, label=r'momentum, rate $3/5=0.6$')
    ax.plot(*x0, 's', color=NAVY, ms=6); ax.plot(0, 0, '*', color=RED, ms=11)
    ax.set_xlim(-3, 13.5); ax.set_ylim(-3.2, 3.2); ax.set_aspect('equal')
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.legend(loc='upper right', fontsize=8)
    ax.set_title('24 steps from the same start')
    return save(fg, 11, 'd2-paths')


# ---------------------------------------------------------------- Day 3
@fig
def d3_sgd():
    """Mean-square error of SGD with constant step: a noise floor that shrinks with batch size."""
    a = np.array([1.0, 2.0, 6.0]); s2 = a.var(); w_star = a.mean(); eta = 0.2
    rng = np.random.default_rng(3)
    fg, ax = new_fig(6.4, 3.5)
    k = np.arange(0, 61)
    for B, c in [(1, ORANGE), (4, TEAL), (None, NAVY)]:
        V = np.empty(61); V[0] = (0 - w_star)**2
        for i in range(60):
            V[i + 1] = (1 - eta)**2 * V[i] + (0 if B is None else eta**2 * s2 / B)
        ax.semilogy(k, V, color=c, lw=2, label='full gradient' if B is None else 'batch $B=%d$' % B)
        if B is not None:
            ax.axhline(eta * s2 / (B * (2 - eta)), color=c, ls=':', lw=1,
                       label=r'floor $\eta\sigma^2/(B(2-\eta))$' if B == 1 else None)
    w = 0.0; run = []
    for i in range(61):
        run.append((w - w_star)**2); w = w - eta * (w - a[rng.integers(3)])
    ax.semilogy(k, run, color=ORANGE, lw=0.8, alpha=0.6, label='one random run, $B=1$')
    ax.set_ylim(1e-8, 30); ax.set_xlabel('step $k$'); ax.set_ylabel(r'$E[e_k^2]$')
    ax.set_title('A constant step size leaves a noise floor')
    ax.legend(loc='lower left', fontsize=8.5)
    return save(fg, 11, 'd3-sgd')


@fig
def d3_adam():
    """Step size against gradient scale for SGD and Adam, and the bias correction of the first moment."""
    fg, (a, b) = new_fig(6.4, 3.4, ncols=2)
    g = np.logspace(-3, 3, 200); lr = 0.05; eps = 1e-8
    a.loglog(g, lr * g, color=ORANGE, label=r'SGD step $\eta g$')
    a.loglog(g, lr * g / (g + eps), color=NAVY, label='Adam, first step')
    a.set_xlabel('gradient size $g$'); a.set_ylabel('size of the first step')
    a.set_title('First step against scale', fontsize=10); a.legend(fontsize=8, loc='upper left')
    a.set_ylim(2e-5, 5e2)
    t = np.arange(1, 31); m = 1 - 0.9**t
    b.plot(t, m, 'o-', color=ORANGE, ms=3.5, lw=1.4, label=r'$m_t$ (raw)')
    b.plot(t, m / (1 - 0.9**t), 'o-', color=NAVY, ms=3.5, lw=1.4, label=r'$\hat m_t$ (corrected)')
    b.axhline(1, color=GREY, lw=0.8, ls=':')
    b.set_xlabel('step $t$'); b.set_ylabel('moment estimate'); b.set_ylim(0, 1.25)
    b.set_title(r'Constant gradient $g=1$', fontsize=10); b.legend(fontsize=8, loc='center right')
    return save(fg, 11, 'd3-adam')


# ---------------------------------------------------------------- Day 4
@fig
def d4_mse():
    """Squared bias, variance and MSE of c times the average (mean 4, variance of the average 3)."""
    mu, s2 = 4.0, 3.0
    cc = np.linspace(0.4, 1.2, 400)
    bias2, var = (cc - 1) ** 2 * mu ** 2, cc ** 2 * s2
    fg, ax = new_fig(6.4, 3.5)
    ax.axvspan(13 / 19, 1, color=PALE, zorder=0)
    ax.plot(cc, bias2, color=TEAL, label='squared bias')
    ax.plot(cc, var, color=ORANGE, label='variance')
    ax.plot(cc, bias2 + var, color=NAVY, lw=2.8, label='MSE (their sum)')
    ax.axhline(s2, color=GREY, ls=':', lw=1.2)
    best = mu ** 2 / (mu ** 2 + s2)
    ax.plot(best, mu ** 2 * s2 / (mu ** 2 + s2), 'o', color=RED, ms=7, zorder=5)
    ax.annotate('minimum at $c^*=16/19$', (best, 48 / 19), (0.66, 5.3), color=RED, fontsize=9,
                arrowprops=dict(arrowstyle='-', color=GREY, lw=0.8))
    ax.plot(1, s2, 'o', color=GREY, ms=6, zorder=5)
    ax.text(1.01, 2.45, 'MSE at $c=1$', color=GREY, fontsize=9)
    ax.set_xlim(0.4, 1.2); ax.set_ylim(0, 6.4)
    ax.set_xlabel('shrink factor $c$'); ax.set_ylabel('error')
    ax.legend(loc='upper right', fontsize=8.5)
    return save(fg, 11, 'd4-mse')


@fig
def d4_shrink():
    """The l1 and l2 objectives for a small data value, and both minimisers as the data value varies."""
    lam, z0 = 0.8, 0.5
    fg, (a, b) = new_fig(6.4, 3.4, ncols=2)
    w = np.linspace(-0.8, 1.2, 401)
    a.plot(w, 0.5 * (w - z0) ** 2 + lam * np.abs(w), color=ORANGE, label=r'$\ell_1$ objective')
    a.plot(w, 0.5 * (w - z0) ** 2 + 0.5 * lam * w ** 2, color=TEAL, label=r'$\ell_2$ objective')
    a.plot(0, 0.5 * z0 ** 2, 'o', color=ORANGE, ms=7, zorder=5)
    w2 = z0 / (1 + lam)
    a.plot(w2, 0.5 * (w2 - z0) ** 2 + 0.5 * lam * w2 ** 2, 'o', color=TEAL, ms=7, zorder=5)
    a.set_xlabel('$w$'); a.set_ylabel('objective'); a.set_ylim(0, 1.5)
    a.set_title('Data value $z=0.5$', fontsize=10)
    a.legend(loc='upper center', fontsize=8)
    z = np.linspace(-3, 3, 601)
    b.axvspan(-lam, lam, color=PALE, zorder=0)
    b.plot(z, z, color=GREY, lw=1, ls=':', label='no penalty')
    b.plot(z, z / (1 + lam), color=TEAL, label=r'$\ell_2$')
    b.plot(z, np.sign(z) * np.maximum(np.abs(z) - lam, 0), color=ORANGE, lw=2.6, label=r'$\ell_1$')
    b.set_xlabel('data value $z$'); b.set_ylabel('minimiser')
    b.set_xlim(-3, 3); b.set_ylim(-3, 3)
    b.set_title('Minimiser against $z$', fontsize=10)
    b.legend(loc='upper left', fontsize=8)
    return save(fg, 11, 'd4-shrink')


# ---------------------------------------------------------------- Day 5
@fig
def d5_tangent():
    """Level curves of x^2 + 4 y^2 meet the line x + 2 y = 6: touching at (3, 1.5), crossing at (5, 0.5)."""
    fg, ax = new_fig(6.4, 3.6)
    X, Y = np.meshgrid(np.linspace(-0.3, 7.3, 500), np.linspace(-1.0, 3.4, 400))
    Z = X ** 2 + 4 * Y ** 2
    ax.contour(X, Y, Z, levels=[6, 12, 34], colors=LIGHT, linewidths=1.0)
    ax.contour(X, Y, Z, levels=[18], colors=TEAL, linewidths=1.8)
    ax.contour(X, Y, Z, levels=[26], colors=ORANGE, linewidths=1.4, linestyles='--')
    xs = np.array([-0.3, 7.3])
    ax.plot(xs, (6 - xs) / 2, color=NAVY, lw=2)
    for p, col in [((3.0, 1.5), TEAL), ((5.0, 0.5), ORANGE)]:
        g = np.array([2 * p[0], 8 * p[1]])
        ax.annotate('', xy=np.array(p) + 0.11 * g, xytext=p,
                    arrowprops=dict(arrowstyle='-|>', color=col, lw=2.2))
        ax.plot(*p, 'o', color=RED, ms=6, zorder=5)
    ax.text(3.75, 2.75, r'$\nabla f=6\,\nabla h$', color=TEAL, fontsize=10)
    ax.text(6.0, 1.15, r'$\nabla f$ tilted', color=ORANGE, fontsize=10)
    ax.text(2.0, 1.05, '$(3,1.5)$', color=RED, fontsize=9)
    ax.text(4.35, 0.05, '$(5,0.5)$', color=RED, fontsize=9)
    ax.text(6.0, -0.35, '$x+2y=6$', color=NAVY, fontsize=9)
    ax.set_aspect('equal'); ax.set_xlim(-0.3, 7.3); ax.set_ylim(-1.0, 3.4)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
    return save(fg, 11, 'd5-tangent')


@fig
def d5_projected():
    """Projected gradient on the unit square for a coupled quadratic, against clipping the free minimiser."""
    H, b = np.array([[2.0, 1.0], [1.0, 2.0]]), np.array([4.2, 2.4])
    value = lambda x, y: 0.5 * (H[0, 0] * x * x + 2 * H[0, 1] * x * y + H[1, 1] * y * y) - b[0] * x - b[1] * y
    fg, ax = new_fig(6.4, 3.9)
    X, Y = np.meshgrid(np.linspace(-0.3, 2.6, 400), np.linspace(-0.4, 1.4, 300))
    ax.fill([0, 1, 1, 0], [0, 0, 1, 1], color=PALE, zorder=0)
    ax.plot([0, 1, 1, 0, 0], [0, 0, 1, 1, 0], color=NAVY, lw=1.6)
    Z = value(X, Y)
    ax.contour(X, Y, Z, levels=[-4.2, -2.6, -1.6], colors=LIGHT, linewidths=1.0, linestyles='solid')
    ax.contour(X, Y, Z, levels=[value(1, 0.7)], colors=TEAL, linewidths=1.8, linestyles='solid')
    ax.contour(X, Y, Z, levels=[value(1, 0.2)], colors=ORANGE, linewidths=1.2, linestyles='--')
    w = np.zeros(2)
    for k in range(6):
        y = w - (H @ w - b) / 3
        new = np.clip(y, 0, 1)
        if k < 2:
            ax.plot([w[0], y[0]], [w[1], y[1]], color=GREY, ls='--', lw=1.2)
            ax.plot([y[0], new[0]], [y[1], new[1]], color=GREY, ls=':', lw=1.2)
            ax.plot(*y, 'o', ms=5, mfc='white', color=GREY)
        ax.annotate('', xy=new, xytext=w, arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=1.6), zorder=4)
        w = new
    ax.plot(0, 0, 's', color=NAVY, ms=6, zorder=5)
    ax.plot(2, 0.2, '*', color=GREY, ms=11, zorder=5)
    ax.plot(1, 0.2, 'X', color=ORANGE, ms=8, zorder=5)
    ax.plot(1, 0.7, 'o', color=RED, ms=7, zorder=6)
    ax.text(2.03, 0.08, 'free minimiser', color=GREY, fontsize=9, va='top', ha='center')
    ax.text(0.95, 0.14, 'clipped', color=ORANGE, fontsize=9, ha='right')
    ax.text(0.93, 0.56, 'answer $(1,0.7)$', color=RED, fontsize=9, ha='right')
    ax.text(0.06, 0.9, 'feasible square', color=NAVY, fontsize=9)
    ax.set_aspect('equal'); ax.set_xlim(-0.3, 2.6); ax.set_ylim(-0.3, 1.3)
    ax.set_xlabel('$w_1$'); ax.set_ylabel('$w_2$')
    return save(fg, 11, 'd5-projected')


if __name__ == '__main__':
    for f in FIGS:
        print(f())
