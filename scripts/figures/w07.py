"""Figures for Week 7 (Ordinary Differential Equations and Difference Equations)."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save
from scipy.integrate import solve_ivp
from scipy.linalg import expm

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

def ode(A, x0, T, n=400):
    """Exact trajectory x(t) = expm(At) x0 on a grid (cross-checked against solve_ivp in verify/w07.py)."""
    ts = np.linspace(0, T, n)
    return ts, np.array([expm(A * t) @ x0 for t in ts]).T


# ---------------------------------------------------------------- Day 1
@fig
def d1_phase_line():
    """x' = x(2-x)(x+1): the graph of f with arrows, and solution curves."""
    f = lambda x: x * (2 - x) * (x + 1)
    fg, (a, b) = new_fig(6.4, 3.5, ncols=2, gridspec_kw={'width_ratios': [1, 1.15]})
    xs = np.linspace(-1.7, 2.7, 300)
    a.plot(xs, f(xs), color=NAVY)
    a.axhline(0, color=GREY, lw=1)
    for x0, stable in [(-1, True), (0, False), (2, True)]:
        a.plot([x0], [0], 'o', ms=9, color=TEAL if stable else RED, mfc=TEAL if stable else 'white', mew=2, zorder=5)
    for xm, d in [(-1.45, 1), (-0.5, -1), (1.0, 1), (2.45, -1)]:
        a.annotate('', xy=(xm + 0.14 * d, 0), xytext=(xm - 0.14 * d, 0),
                   arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=2.2), zorder=4)
    a.set_xlabel('$x$'); a.set_ylabel("$f(x)=x'$"); a.set_ylim(-3.2, 2.2); a.set_xlim(-1.7, 2.7)
    a.set_title('Sign of $f$ gives the direction')
    a.text(-0.95, -2.7, 'stable\n$f^\\prime=-3$', color=TEAL, fontsize=8.5, ha='center')
    a.text(-0.12, 1.3, 'unstable\n$f^\\prime=2$', color=RED, fontsize=8.5, ha='right')
    a.text(1.3, -2.7, 'stable\n$f^\\prime=-6$', color=TEAL, fontsize=8.5, ha='center')
    for x0, c in [(-1.5, GREY), (-0.6, GREY), (-0.1, GREY), (0.1, NAVY), (0.6, NAVY), (1.5, NAVY), (2.6, NAVY)]:
        s = solve_ivp(lambda t, y: f(y), [0, 5], [x0], t_eval=np.linspace(0, 5, 300), rtol=1e-9, atol=1e-11)
        b.plot(s.t, s.y[0], color=c, lw=1.6)
    for lvl, c in [(-1, TEAL), (0, RED), (2, TEAL)]:
        b.axhline(lvl, color=c, lw=1.2, ls='--')
    b.set_xlabel('$t$'); b.set_ylabel('$x(t)$'); b.set_ylim(-1.7, 2.8)
    b.set_title('Solutions settle on stable levels')
    return save(fg, 7, 'd1-phase-line')


@fig
def d1_second_order():
    """Overdamped, critically damped and underdamped solutions, as curves in t and in the (x, v) plane."""
    cases = [('overdamped: $r=-2,-5$', lambda t: (5 * np.exp(-2 * t) - 2 * np.exp(-5 * t)) / 3,
              lambda t: (-10 * np.exp(-2 * t) + 10 * np.exp(-5 * t)) / 3, TEAL),
             ('critical: $r=-3,-3$', lambda t: (1 + 3 * t) * np.exp(-3 * t),
              lambda t: -9 * t * np.exp(-3 * t), ORANGE),
             ('underdamped: $r=-2\\pm3i$', lambda t: np.exp(-2 * t) * (np.cos(3 * t) + 2 / 3 * np.sin(3 * t)),
              lambda t: np.exp(-2 * t) * (-13 / 3) * np.sin(3 * t), NAVY)]
    fg, (a, b) = new_fig(6.4, 3.5, ncols=2)
    t = np.linspace(0, 3.2, 500)
    for lab, x, v, c in cases:
        a.plot(t, x(t), color=c, label=lab)
        b.plot(x(t), v(t), color=c)
        b.plot([1], [0], 'o', color=c, ms=4)
    a.plot(t, np.sqrt(13 / 9) * np.exp(-2 * t) * 1.0, color=NAVY, lw=1, ls=':')
    a.plot(t, -np.sqrt(13 / 9) * np.exp(-2 * t), color=NAVY, lw=1, ls=':')
    a.axhline(0, color=GREY, lw=1)
    a.set_xlabel('$t$'); a.set_ylabel('$x(t)$'); a.set_ylim(-0.9, 1.3)
    a.legend(fontsize=7.5, loc='upper right'); a.set_title('Three damping cases')
    b.set_xlabel('$x$'); b.set_ylabel('$v=x^\\prime$'); b.set_title('The same motions in $(x,v)$')
    b.axhline(0, color=GREY, lw=1); b.axvline(0, color=GREY, lw=1)
    return save(fg, 7, 'd1-second-order')


# ---------------------------------------------------------------- Day 2
EXAMPLES = {
    'stable node': np.array([[-4.0, 2.0], [1.0, -3.0]]),
    'saddle': np.array([[1.0, 2.0], [3.0, 0.0]]),
    'stable spiral': np.array([[1.0, -5.0], [1.0, -3.0]]),
    'centre': np.array([[1.0, -2.0], [5.0, -1.0]]),
}


def portrait(ax, A, lim, title, seeds, eig=True):
    X, Y = np.meshgrid(np.linspace(-lim, lim, 25), np.linspace(-lim, lim, 25))
    U = A[0, 0] * X + A[0, 1] * Y
    V = A[1, 0] * X + A[1, 1] * Y
    ax.streamplot(X, Y, U, V, color=PALE, density=1.1, linewidth=0.9, arrowstyle='-', zorder=1)
    for s in seeds:
        for sign in (1, -1):
            x0 = sign * np.array(s)
            ts = np.linspace(0, 6, 800)
            tr = np.array([expm(A * t) @ x0 for t in ts]).T
            m = (np.abs(tr[0]) < lim * 1.05) & (np.abs(tr[1]) < lim * 1.05)
            idx = np.where(~m)[0]
            end = idx[0] if len(idx) else len(ts)
            ax.plot(tr[0, :end], tr[1, :end], color=NAVY, lw=1.4, zorder=2)
            k = min(end - 1, max(1, end // 5))
            ax.annotate('', xy=(tr[0, k + 1], tr[1, k + 1]), xytext=(tr[0, k], tr[1, k]),
                        arrowprops=dict(arrowstyle='-|>', color=NAVY, lw=1.4), zorder=3)
    if eig:
        w, v = np.linalg.eig(A)
        for wi, vi in zip(w, v.T):
            if abs(wi.imag) < 1e-12:
                d = vi.real / np.linalg.norm(vi.real)
                ax.plot([-lim * d[0], lim * d[0]], [-lim * d[1], lim * d[1]], color=ORANGE, lw=1.6, ls='--', zorder=2)
    ax.plot([0], [0], 'o', color=RED, ms=4, zorder=4)
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect('equal')
    ax.set_title(title, fontsize=9.5)
    ax.set_xticks([]); ax.set_yticks([])


@fig
def d2_portraits():
    """Four phase portraits: node, saddle, spiral, centre."""
    fg, axs = new_fig(6.4, 6.0, nrows=2, ncols=2)
    portrait(axs[0, 0], EXAMPLES['stable node'], 3, 'stable node: $\\lambda=-2,-5$',
             [(1, 0.2), (0.2, 1), (1, -0.9), (0.5, 0.5), (0.3, 1.5), (1.5, 0.3)])
    portrait(axs[0, 1], EXAMPLES['saddle'], 3, 'saddle: $\\lambda=3,-2$',
             [(1, 0.4), (0.4, 1), (1, -0.3), (1.0, 1.4), (0.5, -1.4)])
    portrait(axs[1, 0], EXAMPLES['stable spiral'], 3, 'stable spiral: $\\lambda=-1\\pm i$',
             [(1.0, 1.0), (2.5, 0.5)], eig=False)
    portrait(axs[1, 1], EXAMPLES['centre'], 3, 'centre: $\\lambda=\\pm3i$',
             [(0.5, 0), (1.0, 0), (1.6, 0)], eig=False)
    return save(fg, 7, 'd2-portraits')


@fig
def d2_trace_det():
    """The trace-determinant plane with the classification regions."""
    fg, ax = new_fig(6.4, 4.4)
    tau = np.linspace(-8, 8, 600)
    par = tau ** 2 / 4
    top = 12
    ax.fill_between(tau, par, top, where=tau < 0, color='#DCEBEE', zorder=0)
    ax.fill_between(tau, par, top, where=tau > 0, color='#F5E3D2', zorder=0)
    ax.fill_between(tau, 0, np.minimum(par, top), where=tau < 0, color='#E3EFF3', zorder=0)
    ax.fill_between(tau, 0, np.minimum(par, top), where=tau > 0, color='#FAEEE2', zorder=0)
    ax.fill_between(tau, -8, 0, color='#F3DAD5', zorder=0)
    ax.plot(tau, par, color=NAVY, lw=2)
    ax.axhline(0, color=NAVY, lw=1.6); ax.axvline(0, color=GREY, lw=1)
    ax.text(-3.0, 8.6, 'stable spiral', color=TEAL, fontsize=10, ha='center')
    ax.text(4.6, 10.2, 'unstable spiral', color=ORANGE, fontsize=10, ha='center')
    ax.text(-6.6, 2.2, 'stable node', color=TEAL, fontsize=10, ha='center')
    ax.text(6.6, 2.2, 'unstable node', color=ORANGE, fontsize=10, ha='center')
    ax.text(0, -7.2, 'saddle (unstable)', color=RED, fontsize=10, ha='center')
    ax.text(0.2, 11.0, 'centres', color=NAVY, fontsize=9)
    ax.text(3.2, 6.4, '$\\Delta=\\tau^2/4$', color=NAVY, fontsize=9)
    ax.text(-7.9, 0.5, '$\\Delta=0$', color=NAVY, fontsize=9)
    for name, A in EXAMPLES.items():
        tr, de = np.trace(A), np.linalg.det(A)
        ax.plot([tr], [de], 'o', color=RED if name == 'saddle' else NAVY, ms=6, zorder=5)
        low = tr < -6   # below the point there, so that the label does not cross the parabola
        ax.text(tr if low else tr + 0.3, de - 1.5 if low else de + 0.5, '$(%g,\\,%g)$' % (tr, round(de)), fontsize=8.5, color=NAVY, ha='center' if low else 'left')
    ax.set_xlim(-8, 8); ax.set_ylim(-8, 12)
    ax.set_xlabel('trace $\\tau$'); ax.set_ylabel('determinant $\\Delta$')
    ax.set_title('Stable exactly when $\\tau<0$ and $\\Delta>0$')
    return save(fg, 7, 'd2-trace-det')


# ---------------------------------------------------------------- Day 3
@fig
def d3_transient():
    """A stable matrix whose solution grows before it decays."""
    A = np.array([[-1.0, 10.0], [0.0, -3.0]])
    S = np.array([[-1.0, 0.0], [0.0, -3.0]])
    x0 = np.array([0.0, 1.0])
    fg, (a, b) = new_fig(6.4, 3.4, ncols=2)
    ts, tr = ode(A, x0, 6)
    _, tr2 = ode(S, x0, 6)
    a.plot(ts, np.linalg.norm(tr, axis=0), color=ORANGE, label='$A$: eigenvalues $-1,-3$, off-diagonal $10$')
    a.plot(ts, np.linalg.norm(tr2, axis=0), color=TEAL, label='$S$: eigenvalues $-1,-3$, off-diagonal $0$')
    a.axvline(np.log(3) / 2, color=GREY, ls=':', lw=1)
    a.text(np.log(3) / 2 + 0.1, 0.15, '$t=(\\ln3)/2$', color=GREY, fontsize=8.5)
    a.set_xlabel('$t$'); a.set_ylabel('$\\Vert x(t)\\Vert$'); a.set_xlim(0, 4); a.set_ylim(0, 2.7)
    a.legend(fontsize=7.5, loc='upper right'); a.set_title('Same eigenvalues, different transient')
    b.plot(tr[0], tr[1], color=ORANGE)
    b.plot(tr2[0], tr2[1], color=TEAL)
    b.plot([0], [1], 'o', color=NAVY, ms=5)
    b.annotate('start', xy=(0, 1), xytext=(0.35, 1.05), fontsize=8.5, color=NAVY)
    b.set_xlabel('$x_1$'); b.set_ylabel('$x_2$'); b.set_title('Paths from $x(0)=(0,1)^\\top$')
    b.set_xlim(-0.2, 2.3); b.set_ylim(-0.2, 1.3)
    return save(fg, 7, 'd3-transient')


# ---------------------------------------------------------------- Day 4
@fig
def d4_sequences():
    """Scalar sequences a^k and a spiral of x_{k+1} = Ax_k."""
    fg, (a, b) = new_fig(6.4, 3.5, ncols=2)
    k = np.arange(0, 16)
    for av, c in [(0.8, TEAL), (-0.9, NAVY), (1.0, GREY), (1.1, ORANGE)]:
        a.plot(k, av ** k, 'o-', ms=3.5, lw=1.2, color=c, label='$a=%g$' % av)
    a.axhline(0, color=GREY, lw=0.8)
    a.set_ylim(-1.3, 4.2); a.set_xlabel('step $k$'); a.set_ylabel('$a^k$')
    a.legend(fontsize=8, ncols=2, loc='upper left'); a.set_title('Scalar: only $|a|$ matters')
    A = np.array([[0.5, -0.6], [0.6, 0.5]])
    x = np.array([1.0, 0.0]); pts = [x]
    for _ in range(14):
        x = A @ x; pts.append(x)
    pts = np.array(pts).T
    b.plot(pts[0], pts[1], 'o-', ms=4, lw=1.2, color=NAVY)
    b.plot(pts[0, 0], pts[1, 0], 'o', color=RED, ms=6)
    b.plot([0], [0], '+', color=GREY, ms=8)
    b.set_aspect('equal'); b.set_xlabel('$x_1$'); b.set_ylabel('$x_2$')
    b.set_title('Planar: $\\lambda=0.5\\pm0.6i$, $|\\lambda|=0.78$')
    return save(fg, 7, 'd4-sequences')


@fig
def d4_exp_map():
    """Left half-plane for x' = Ax and unit disc for x_{k+1} = Bx_k, linked by lambda -> exp(h lambda)."""
    fg, (a, b) = new_fig(6.4, 3.5, ncols=2)
    h = 0.5
    lam = np.array([-1.5 + 0j, -0.4 + 2.0j, -0.4 - 2.0j, 0.3 + 1.0j, 0.3 - 1.0j])
    a.axvspan(-3, 0, color='#DCEBEE', zorder=0)
    a.axvline(0, color=NAVY, lw=1.6); a.axhline(0, color=GREY, lw=0.8)
    for l in lam:
        a.plot([l.real], [l.imag], 'o', color=TEAL if l.real < 0 else ORANGE, ms=7, zorder=3)
    a.set_xlim(-3, 1.2); a.set_ylim(-3, 3); a.set_aspect('equal')
    a.set_xlabel('Re $\\lambda$'); a.set_ylabel('Im $\\lambda$')
    a.set_title('ODE: stable if Re $\\lambda<0$')
    a.text(-2.95, -2.8, 'stable half-plane', color=TEAL, fontsize=8.5)
    th = np.linspace(0, 2 * np.pi, 300)
    b.fill(np.cos(th), np.sin(th), color='#DCEBEE', zorder=0)
    b.plot(np.cos(th), np.sin(th), color=NAVY, lw=1.6)
    b.axhline(0, color=GREY, lw=0.8); b.axvline(0, color=GREY, lw=0.8)
    mu = np.exp(h * lam)
    for m, l in zip(mu, lam):
        b.plot([m.real], [m.imag], 'o', color=TEAL if l.real < 0 else ORANGE, ms=7, zorder=3)
    b.set_xlim(-1.5, 1.7); b.set_ylim(-1.5, 1.5); b.set_aspect('equal')
    b.set_xlabel('Re $\\mu$'); b.set_ylabel('Im $\\mu$')
    b.set_title('Samples every $h=0.5$: $\\mu=e^{h\\lambda}$')
    b.text(-1.45, -1.4, 'stable disc $|\\mu|<1$', color=TEAL, fontsize=8.5)
    return save(fg, 7, 'd4-exp-map')


# ---------------------------------------------------------------- Day 5
def R_euler(z): return 1 + z
def R_heun(z): return 1 + z + z ** 2 / 2
def R_rk4(z): return 1 + z + z ** 2 / 2 + z ** 3 / 6 + z ** 4 / 24


@fig
def d5_regions():
    """Stability regions |R(z)| <= 1 of Euler, Heun and RK4 in the z = h*lambda plane."""
    from matplotlib.patches import Patch
    fg, ax = new_fig(6.4, 4.0)
    xr, yr = np.linspace(-3.6, 3.8, 800), np.linspace(-3.4, 3.4, 800)
    X, Y = np.meshgrid(xr, yr); Z = X + 1j * Y
    for R, c in [(R_rk4, NAVY), (R_heun, TEAL), (R_euler, ORANGE)]:
        ax.contourf(X, Y, np.abs(R(Z)), levels=[0, 1], colors=[c], alpha=0.28, zorder=1)
        ax.contour(X, Y, np.abs(R(Z)), levels=[1], colors=[c], linewidths=1.8, zorder=2)
    ax.axhline(0, color=GREY, lw=0.8); ax.axvline(0, color=GREY, lw=0.8)
    ax.plot([-2], [0], 'o', color=ORANGE, ms=5, zorder=5); ax.plot([-2.7853], [0], 'o', color=NAVY, ms=5, zorder=5)
    ax.text(-2.0, -0.42, '$-2$', fontsize=8.5, color=ORANGE, ha='center', zorder=6, bbox=dict(fc='white', ec='none', pad=0.5))
    ax.annotate('$-2.785$', xy=(-2.7853, 0), xytext=(-2.85, 0.4), fontsize=8.5, color=NAVY, ha='center')
    ax.legend(handles=[Patch(color=ORANGE, alpha=0.5, label='Euler'), Patch(color=TEAL, alpha=0.5, label='Heun (RK2)'),
                       Patch(color=NAVY, alpha=0.5, label='RK4')], loc='center right', fontsize=9)
    ax.set_aspect('equal'); ax.set_xlim(-3.6, 3.8); ax.set_ylim(-3.4, 3.4)
    ax.set_xlabel('Re $z$, with $z=h\\lambda$'); ax.set_ylabel('Im $z$')
    ax.set_title('Stable when $h\\lambda$ lies inside the region')
    return save(fg, 7, 'd5-regions')


def step_method(R, z, n):
    return R(z) ** n


@fig
def d5_order():
    """Global error at t = 1 against step size for x' = -x, x(0) = 1."""
    fg, ax = new_fig(6.4, 3.8)
    hs = np.array([0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625])
    exact = np.exp(-1.0)
    for R, c, lab, p in [(R_euler, ORANGE, 'Euler (order 1)', 1), (R_heun, TEAL, 'Heun (order 2)', 2), (R_rk4, NAVY, 'RK4 (order 4)', 4)]:
        err = np.array([abs(R(-h) ** int(round(1 / h)) - exact) for h in hs])
        ax.loglog(hs, err, 'o-', color=c, ms=4, label=lab)
        ax.loglog(hs, err[0] * (hs / hs[0]) ** p, color=c, lw=0.9, ls=':')
    ax.minorticks_off(); ax.set_xticks(hs); ax.set_xticklabels(['0.5', '0.25', '0.125', '0.0625', '0.031', '0.016'], fontsize=8)
    ax.set_xlabel('step size $h$'); ax.set_ylabel('error at $t=1$')
    ax.legend(fontsize=8.5, loc='lower right'); ax.set_title('Halving $h$ divides the error by $2^p$')
    return save(fg, 7, 'd5-order')


@fig
def d5_behaviour():
    """Euler on x' = -8x for three step sizes, and Euler against RK4 on a rotation."""
    fg, (a, b) = new_fig(6.4, 3.6, ncols=2)
    tt = np.linspace(0, 1.25, 300)
    a.plot(tt, np.exp(-8 * tt), color=GREY, lw=1.4, label='exact')
    for h, c in [(0.075, TEAL), (0.1875, ORANGE), (0.3125, RED)]:
        n = int(round(1.25 / h)); t = h * np.arange(n + 1)
        a.plot(t, (1 - 8 * h) ** np.arange(n + 1), 'o-', color=c, ms=3.5, lw=1.2, label='$h=%g$' % h)
    a.set_ylim(-2.2, 1.4); a.set_xlabel('$t$'); a.set_ylabel('$x$')
    a.legend(fontsize=7.5, loc='lower left'); a.set_title("Euler on $x^\\prime=-8x$ (limit $h<0.25$)")
    a.axhline(0, color=GREY, lw=0.8)
    w, h = 3.0, 0.05
    n = int(round(2 * 2 * np.pi / w / h))
    A = np.array([[0, w], [-w, 0.0]])
    xe = np.array([1.0, 0.0]); xr = xe.copy(); pe, pr = [xe], [xr]
    for _ in range(n):
        xe = xe + h * (A @ xe); pe.append(xe)
        k1 = A @ xr; k2 = A @ (xr + h / 2 * k1); k3 = A @ (xr + h / 2 * k2); k4 = A @ (xr + h * k3)
        xr = xr + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); pr.append(xr)
    pe, pr = np.array(pe).T, np.array(pr).T
    th = np.linspace(0, 2 * np.pi, 200)
    b.plot(np.cos(th), np.sin(th), color=GREY, lw=1.2, label='exact orbit')
    b.plot(pe[0], pe[1], color=ORANGE, lw=1.2, label='Euler')
    b.plot(pr[0], pr[1], color=NAVY, lw=1.6, ls='--', label='RK4')
    b.set_aspect('equal'); b.set_xlim(-3, 3); b.set_ylim(-3, 3)
    b.set_xlabel('$x_1$'); b.set_ylabel('$x_2$'); b.legend(fontsize=7.5, loc='lower left')
    b.set_title('Rotation, $h=0.05$, two turns')
    return save(fg, 7, 'd5-behaviour')


# ---------------------------------------------------------------- Day 6
@fig
def d6_three_regions():
    """For a fixed h, the eigenvalues lambda for which Euler is stable form a disc."""
    fg, ax = new_fig(6.4, 3.8)
    ax.axvspan(-8, 0, color='#DCEBEE', zorder=0)
    ax.axvline(0, color=NAVY, lw=1.6)
    th = np.linspace(0, 2 * np.pi, 300)
    h = 0.25
    ax.fill(-1 / h + np.cos(th) / h, np.sin(th) / h, color=ORANGE, alpha=0.35, zorder=1)
    ax.plot(-1 / h + np.cos(th) / h, np.sin(th) / h, color=ORANGE, lw=1.8, zorder=2)
    ax.axhline(0, color=GREY, lw=0.8)
    pts = [(-3.0, 0.0, 'a'), (-6.0, 0.0, 'b'), (-1.0, 3.0, 'c'), (-1.0, 5.2, 'd')]
    for x, y, lab in pts:
        inside = abs(1 + h * (x + 1j * y)) < 1
        ax.plot([x], [y], 'o', color=TEAL if inside else RED, ms=7, zorder=4)
        ax.text(x + 0.18, y + 0.25, lab, fontsize=9, color=NAVY)
    ax.text(-7.8, -5.7, 'true decay: Re $\\lambda<0$', color=TEAL, fontsize=8.5)
    ax.text(-4.0, 0.9, 'Euler stable\n($h=0.25$)', color=ORANGE, fontsize=8.5, ha='center')
    ax.set_xlim(-8, 2); ax.set_ylim(-6.2, 6.2); ax.set_aspect('equal')
    ax.set_xlabel('Re $\\lambda$'); ax.set_ylabel('Im $\\lambda$')
    ax.set_title('Euler stability is a disc inside the left half-plane')
    return save(fg, 7, 'd6-three-regions')


if __name__ == '__main__':
    for f in FIGS:
        print(f())
