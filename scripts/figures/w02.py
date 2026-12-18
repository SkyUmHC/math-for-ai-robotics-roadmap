"""Figures for Week 2 (Linear Algebra I). One function per figure, decorated with the fig decorator."""
from style import plt, np, NAVY, TEAL, ORANGE, RED, GREY, LIGHT, PALE, new_fig, save
from matplotlib.patches import Polygon, Circle, Rectangle, FancyBboxPatch

FIGS = []
def fig(f):
    FIGS.append(f)
    return f

def arrow(ax, p, q, color, lw=2.0, ls='-', z=3):
    ax.annotate('', xy=tuple(q), xytext=tuple(p),
                arrowprops=dict(arrowstyle='-|>', color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0), zorder=z)

@fig
def d1_norm_balls():
    """Unit balls of the l0 count, l1, l2 and l-infinity in the plane."""
    fg, axs = plt.subplots(1, 4, figsize=(6.4, 2.0), constrained_layout=True)
    th = np.linspace(0, 2 * np.pi, 400)
    shapes = [None,
              Polygon([(1, 0), (0, 1), (-1, 0), (0, -1)], closed=True),
              None,
              Polygon([(1, 1), (-1, 1), (-1, -1), (1, -1)], closed=True)]
    titles = [r'$\ell_0$ count $\leq 1$', r'$\ell_1\leq1$', r'$\ell_2\leq1$', r'$\ell_\infty\leq1$']
    for k, ax in enumerate(axs):
        ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45); ax.set_aspect('equal')
        ax.set_xticks([-1, 0, 1]); ax.set_yticks([-1, 0, 1]); ax.tick_params(labelsize=8)
        ax.set_title(titles[k], fontsize=10)
        if k == 0:
            ax.plot([-1.3, 1.3], [0, 0], color=ORANGE, lw=3.2, solid_capstyle='round')
            ax.plot([0, 0], [-1.3, 1.3], color=ORANGE, lw=3.2, solid_capstyle='round')
            ax.text(0.12, 0.95, 'axes only', color=GREY, fontsize=8)
        elif k == 2:
            ax.add_patch(Circle((0, 0), 1, facecolor=PALE, edgecolor=NAVY, lw=2.0))
        else:
            shapes[k].set_facecolor(PALE); shapes[k].set_edgecolor(NAVY); shapes[k].set_linewidth(2.0)
            ax.add_patch(shapes[k])
    return save(fg, 2, 'd1-norm-balls')

@fig
def d1_sparse():
    """The smallest l1 ball and the smallest l2 ball that touch the line x + 2y = 4."""
    fg, ax = new_fig(6.4, 3.4)
    xs = np.array([-1.0, 4.6]); ax.plot(xs, (4 - xs) / 2, color=NAVY, lw=2.2)
    ax.add_patch(Polygon([(2, 0), (0, 2), (-2, 0), (0, -2)], closed=True, facecolor=PALE, edgecolor=ORANGE, lw=2.0, alpha=0.9, zorder=1))
    r = np.sqrt(3.2)
    ax.add_patch(Circle((0, 0), r, facecolor='none', edgecolor=TEAL, lw=2.0, ls='--', zorder=2))
    ax.plot([0], [2], 'o', color=ORANGE, ms=8, zorder=5); ax.plot([0.8], [1.6], 'o', color=TEAL, ms=8, zorder=5)
    ax.annotate(r'$\ell_1$ ball touches at $(0,2)$' '\none nonzero entry', xy=(0, 2), xytext=(-2.5, 3.2), color=ORANGE, fontsize=9,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.2))
    ax.annotate(r'$\ell_2$ ball touches at $(0.8,1.6)$' '\ntwo nonzero entries', xy=(0.8, 1.6), xytext=(1.3, 3.2), color=TEAL, fontsize=9,
                arrowprops=dict(arrowstyle='-', color=TEAL, lw=1.2))
    ax.text(2.6, 1.05, r'$x+2y=4$', color=NAVY, fontsize=10, rotation=-27)
    ax.set_xlim(-2.6, 4.7); ax.set_ylim(-2.3, 3.9); ax.set_aspect('equal')
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$')
    ax.set_title('Growing a diamond meets the line at a corner')
    return save(fg, 2, 'd1-sparse')

@fig
def d2_row_column():
    """Row picture and column picture of x - y = -1, 2x + y = 7."""
    fg, (a, b) = plt.subplots(1, 2, figsize=(6.4, 3.3), constrained_layout=True)
    xs = np.linspace(-1, 4, 50)
    a.plot(xs, xs + 1, color=NAVY, lw=2.2); a.plot(xs, 7 - 2 * xs, color=TEAL, lw=2.2)
    a.plot([2], [3], 'o', color=ORANGE, ms=9, zorder=5)
    a.text(2.3, 3.75, '$(2,3)$', color=ORANGE, fontsize=10)
    a.legend(handles=[plt.Line2D([], [], color=NAVY, lw=2.2, label=r'$x-y=-1$'), plt.Line2D([], [], color=TEAL, lw=2.2, label=r'$2x+y=7$')], loc='upper right', fontsize=9)
    a.set_xlim(-1, 4); a.set_ylim(-1, 7.5); a.set_xlabel('$x$'); a.set_ylabel('$y$'); a.set_title('Row picture')
    a1, a2 = np.array([1, 2.0]), np.array([-1, 1.0])
    arrow(b, (0, 0), 2 * a1, NAVY); arrow(b, 2 * a1, 2 * a1 + 3 * a2, TEAL); arrow(b, (0, 0), 2 * a1 + 3 * a2, RED, lw=2.4)
    arrow(b, (0, 0), a1, NAVY, lw=1.0, ls='--'); arrow(b, (0, 0), a2, TEAL, lw=1.0, ls='--')
    b.text(1.25, 1.7, '$2a_1$', color=NAVY, fontsize=10); b.text(1.0, 6.1, '$3a_2$', color=TEAL, fontsize=10)
    b.text(-1.75, 3.4, '$b$', color=RED, fontsize=11)
    b.text(0.25, 0.15, '$a_1$', color=NAVY, fontsize=9); b.text(-1.2, 0.55, '$a_2$', color=TEAL, fontsize=9)
    b.set_xlim(-2.6, 3.0); b.set_ylim(-0.5, 8); b.set_xlabel('first entry'); b.set_ylabel('second entry'); b.set_title('Column picture')
    return save(fg, 2, 'd2-row-column')

@fig
def d2_unit_square():
    """The unit square and its image under B = [[1, 1], [-1, 2]]."""
    fg, (a, b) = plt.subplots(1, 2, figsize=(6.4, 3.0), constrained_layout=True)
    a.add_patch(Polygon([(0, 0), (1, 0), (1, 1), (0, 1)], closed=True, facecolor=PALE, edgecolor=GREY, lw=1.2))
    arrow(a, (0, 0), (1, 0), NAVY); arrow(a, (0, 0), (0, 1), TEAL)
    a.text(0.45, -0.22, '$e_1$', color=NAVY, fontsize=11); a.text(-0.3, 0.45, '$e_2$', color=TEAL, fontsize=11)
    a.text(0.3, 0.4, 'area 1', color=GREY, fontsize=9)
    a.set_xlim(-0.7, 2.5); a.set_ylim(-1.4, 2.7); a.set_aspect('equal'); a.set_title('Before')
    P = [(0, 0), (1, -1), (2, 1), (1, 2)]
    b.add_patch(Polygon(P, closed=True, facecolor=PALE, edgecolor=GREY, lw=1.2))
    arrow(b, (0, 0), (1, -1), NAVY); arrow(b, (0, 0), (1, 2), TEAL)
    b.text(1.05, -1.05, '$Be_1=(1,-1)$', color=NAVY, fontsize=9); b.text(-0.6, 2.3, '$Be_2=(1,2)$', color=TEAL, fontsize=9, ha='left')
    b.text(1.0, 0.45, r'area $=\det B=3$', color=RED, fontsize=9.5, ha='center')
    b.set_xlim(-0.7, 2.5); b.set_ylim(-1.4, 2.7); b.set_aspect('equal'); b.set_title('After multiplying by $B$')
    return save(fg, 2, 'd2-unit-square')

@fig
def d3_three_cases():
    """Two lines in the plane: one solution, none, infinitely many."""
    fg, axs = plt.subplots(1, 3, figsize=(6.4, 2.5), constrained_layout=True)
    xs = np.linspace(-0.5, 4.5, 20)
    for ax in axs:
        ax.set_xlim(-0.5, 4.5); ax.set_ylim(-0.5, 4.5); ax.set_aspect('equal'); ax.set_xticks([0, 2, 4]); ax.set_yticks([0, 2, 4])
        ax.tick_params(labelsize=8)
    a, b, c = axs
    a.plot(xs, 2 - xs, color=NAVY, lw=2.2); a.plot(xs, xs, color=TEAL, lw=2.2); a.plot([1], [1], 'o', color=ORANGE, ms=8, zorder=5)
    a.set_title('one solution', fontsize=10); a.annotate('$(1,1)$', xy=(1.05, 1.0), xytext=(2.1, 0.95), color=ORANGE, fontsize=9, arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.0))
    b.plot(xs, 2 - xs, color=NAVY, lw=2.2); b.plot(xs, 4 - xs, color=TEAL, lw=2.2)
    b.set_title('no solution', fontsize=10); b.text(0.1, 0.2, r'$0=2$', color=RED, fontsize=10)
    c.plot(xs, 2 - xs, color=NAVY, lw=4.5, alpha=0.6); c.plot(xs, 2 - xs, color=TEAL, lw=1.8, ls='--')
    c.set_title('infinitely many', fontsize=10); c.text(0.1, 0.2, r'$0=0$', color=RED, fontsize=10)
    return save(fg, 2, 'd3-three-cases')

@fig
def d4_cost_curves():
    """Operation counts of the two groupings of the attention product, d = 40."""
    d = 40
    N = np.logspace(1, 4, 200)
    fg, ax = new_fig(6.4, 3.6)
    ax.loglog(N, 4 * N ** 2 * d, color=ORANGE, label=r'$(QK^\top)V$: $4N^2d$')
    ax.loglog(N, 4 * N * d ** 2, color=NAVY, label=r'$Q(K^\top V)$: $4Nd^2$')
    ax.axvline(d, color=GREY, lw=1.0, ls=':')
    ax.text(d * 1.15, 2.5e4, '$N=d$: equal cost', color=GREY, fontsize=9)
    n0 = 2000
    hi, lo = 4 * n0 ** 2 * d, 4 * n0 * d ** 2
    ax.plot([n0, n0], [lo, hi], color=RED, lw=1.8); ax.plot([n0], [hi], 'o', color=ORANGE); ax.plot([n0], [lo], 'o', color=NAVY)
    ax.text(n0 * 0.62, np.sqrt(hi * lo), 'factor 50\nat $N=2000$', color=RED, fontsize=9, ha='right', va='center')
    ax.set_xlabel('number of tokens $N$'); ax.set_ylabel('operations')
    ax.set_title('Regrouping the product removes a factor $N/d$')
    ax.legend(loc='upper left', fontsize=9)
    return save(fg, 2, 'd4-cost-curves')

@fig
def d4_blocks():
    """Row blocks and column blocks of a weight matrix on two devices."""
    fg, axs = plt.subplots(2, 1, figsize=(6.4, 4.4), constrained_layout=True)
    C1, C2 = LIGHT, '#F0C08A'
    def box(ax, x, y, w, h, fc, label, fs=10):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=NAVY, lw=1.4))
        ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=fs, color=NAVY)
    for ax in axs:
        ax.set_xlim(0, 12); ax.set_ylim(0, 3.2); ax.axis('off')
    a, b = axs
    a.set_title('Row blocks: each device makes its own part of the output')
    box(a, 0.5, 1.6, 2.6, 1.1, C1, '$W_1$'); box(a, 0.5, 0.5, 2.6, 1.1, C2, '$W_2$')
    a.text(3.7, 1.6, r'$\times$', fontsize=14, ha='center', va='center'); box(a, 4.2, 0.5, 0.9, 2.2, PALE, '$x$')
    a.text(5.8, 1.6, '=', fontsize=14, ha='center', va='center')
    box(a, 6.4, 1.6, 1.5, 1.1, C1, '$W_1x$'); box(a, 6.4, 0.5, 1.5, 1.1, C2, '$W_2x$')
    a.text(8.4, 1.6, r'stacked: no sum' '\nneeded', fontsize=9, color=GREY, va='center')
    b.set_title('Column blocks: partial results that must be added')
    box(b, 0.5, 0.5, 1.3, 2.2, C1, '$W_1$'); box(b, 1.8, 0.5, 1.3, 2.2, C2, '$W_2$')
    b.text(3.7, 1.6, r'$\times$', fontsize=14, ha='center', va='center')
    box(b, 4.2, 1.6, 0.9, 1.1, C1, '$x_1$'); box(b, 4.2, 0.5, 0.9, 1.1, C2, '$x_2$')
    b.text(5.8, 1.6, '=', fontsize=14, ha='center', va='center')
    box(b, 6.2, 0.9, 1.6, 1.4, C1, '$W_1x_1$'); b.text(8.2, 1.6, '+', fontsize=14, ha='center', va='center'); box(b, 8.6, 0.9, 1.6, 1.4, C2, '$W_2x_2$')
    b.text(10.8, 1.6, 'add\nacross\ndevices', fontsize=9, color=GREY, va='center')
    return save(fg, 2, 'd4-blocks')

@fig
def d5_four_subspaces():
    """The four fundamental subspaces of the 3 x 4 matrix of Day 5, Example 1 (r = 2)."""
    fg, ax = plt.subplots(figsize=(6.4, 3.9), constrained_layout=True)
    ax.set_xlim(0, 12); ax.set_ylim(-0.7, 7.4); ax.axis('off')
    def region(x, y, w, h, fc, title, dim):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.05,rounding_size=0.25', facecolor=fc, edgecolor=NAVY, lw=1.4))
        ax.text(x + w / 2, y + h * 0.62, title, ha='center', va='center', fontsize=10, color=NAVY)
        ax.text(x + w / 2, y + h * 0.28, dim, ha='center', va='center', fontsize=9.5, color=GREY)
    ax.add_patch(Rectangle((0.2, 0.3), 4.6, 6.2, facecolor='none', edgecolor=GREY, lw=1.0))
    ax.add_patch(Rectangle((7.2, 0.3), 4.6, 6.2, facecolor='none', edgecolor=GREY, lw=1.0))
    ax.text(2.5, 6.85, r'$\mathbb{R}^n$ with $n=4$', ha='center', fontsize=10.5, color=NAVY)
    ax.text(9.5, 6.85, r'$\mathbb{R}^m$ with $m=3$', ha='center', fontsize=10.5, color=NAVY)
    region(0.6, 3.4, 3.8, 2.6, PALE, 'row space', r'$\dim=r=2$')
    region(0.6, 0.7, 3.8, 2.3, '#F6E3CF', 'null space', r'$\dim=n-r=2$')
    region(7.6, 3.4, 3.8, 2.6, PALE, 'column space', r'$\dim=r=2$')
    region(7.6, 0.7, 3.8, 2.3, '#F6E3CF', 'left null space', r'$\dim=m-r=1$')
    arrow(ax, (4.45, 4.8), (7.55, 4.8), TEAL, lw=2.2); ax.text(6.0, 5.1, r'$Ax_r=b$', ha='center', color=TEAL, fontsize=10)
    arrow(ax, (4.45, 1.6), (7.55, 1.6), RED, lw=2.2); ax.text(6.0, 1.9, r'$Ax_n=0$', ha='center', color=RED, fontsize=10)
    ax.text(6.0, -0.25, r'row space $\perp$ null space, and column space $\perp$ left null space', ha='center', va='center', fontsize=9, color=GREY)
    ax.set_title('Each space splits into two perpendicular pieces', fontsize=11)
    return save(fg, 2, 'd5-four-subspaces')

@fig
def d5_column_plane():
    """The column space of A = [[1,0],[0,1],[1,2]] as a plane in R^3, its normal, and a vector off the plane."""
    from matplotlib.lines import Line2D
    fg = plt.figure(figsize=(6.4, 4.2), constrained_layout=True)
    ax = fg.add_subplot(projection='3d')
    g = np.linspace(-0.5, 1.3, 3); X, Y = np.meshgrid(g, g); Z = X + 2 * Y
    ax.plot_surface(X, Y, Z, color=LIGHT, alpha=0.35, linewidth=0, shade=False)
    for v, col in (((1, 0, 1), NAVY), ((0, 1, 2), NAVY)):
        ax.quiver(0, 0, 0, *v, color=col, linewidth=2.4, arrow_length_ratio=0.1)
    ax.quiver(0, 0, 0, 0.7, 1.4, -0.7, color=RED, linewidth=2.4, arrow_length_ratio=0.1)
    ax.text(1.05, 0.0, 1.05, '$a_1$', color=NAVY, fontsize=11); ax.text(0.0, 1.05, 2.1, '$a_2$', color=NAVY, fontsize=11)
    ax.text(0.75, 1.5, -0.95, '$y$', color=RED, fontsize=11)
    ax.scatter([1], [1], [1], color=ORANGE, s=50, depthshade=False)
    ax.text(1.08, 1.0, 1.0, '$b$', color=ORANGE, fontsize=11)
    ax.set_xlabel('$x$'); ax.set_ylabel('$y$'); ax.set_zlabel('$z$')
    ax.set_xlim(-0.5, 1.3); ax.set_ylim(-0.5, 1.6); ax.set_zlim(-1.2, 3.4)
    ax.view_init(elev=14, azim=-35)
    ax.legend(handles=[Line2D([], [], color=NAVY, lw=2.4, label=r'columns $a_1,a_2$ span the plane $z=x+2y$'),
                       Line2D([], [], color=RED, lw=2.4, label=r'left null vector $y=(1,2,-1)$, normal to the plane'),
                       Line2D([], [], color=ORANGE, marker='o', ls='', label=r'$b=(1,1,1)$, off the plane')],
              loc='upper left', fontsize=8, bbox_to_anchor=(-0.02, 1.02))
    return save(fg, 2, 'd5-column-plane')

if __name__ == '__main__':
    for f in FIGS:
        print(f())
