"""Verification for Week 2 (Linear Algebra I). Every number in the new lesson material is recomputed here."""
import itertools
import numpy as np, sympy as sp
from _check import Checker, same_output
c = Checker(2)
R = sp.Rational
M = sp.Matrix

def _same(g, w):
    if isinstance(g, (list, tuple)) or isinstance(w, (list, tuple)):
        return isinstance(g, (list, tuple)) and isinstance(w, (list, tuple)) and len(g) == len(w) and all(_same(a, b) for a, b in zip(g, w))
    g, w = sp.sympify(g), sp.sympify(w)
    if isinstance(g, sp.MatrixBase) or isinstance(w, sp.MatrixBase):
        return isinstance(g, sp.MatrixBase) and isinstance(w, sp.MatrixBase) and g.shape == w.shape and (g - w).applyfunc(sp.simplify) == sp.zeros(*g.shape)
    return bool(sp.simplify(g - w) == 0)

def _exact(label, got, want):
    """Exact comparison that also accepts lists of sympy objects."""
    c.n += 1
    if not _same(got, want):
        c.failed.append('%s: got %s, expected %s' % (label, got, want))
c.exact = _exact

def dot(u, v):
    return (M(u).T * M(v))[0]

def n2sq(u):
    return dot(u, u)

# ---- Day 1: vectors, the dot product and norms
c.exact('D1 2a-3b', 2 * M([2, -1, 3]) - 3 * M([1, 4, 0]), M([1, -14, 6]))
u, v = [2, 1, 3], [1, -2, 4]
c.exact('D1 dot (2,1,3).(1,-2,4)', dot(u, v), 12)
c.exact('D1 |u|^2', n2sq(u), 14)
c.close('D1 |u|', np.sqrt(14), 3.742, 1e-3)
c.exact('D1 u-v', M(u) - M(v), M([1, 3, -1]))
c.exact('D1 |u-v|^2', n2sq(M(u) - M(v)), 11)
c.close('D1 |u-v|', np.sqrt(11), 3.317, 1e-3)
c.exact('D1 perpendicular pair', dot([1, 2, -1], [3, -1, 1]), 0)
# worked example 1: cosine
u1, v1 = [1, 2, 2], [2, 3, 6]
c.exact('D1 ex1 dot', dot(u1, v1), 20)
c.exact('D1 ex1 |u|', sp.sqrt(n2sq(u1)), 3); c.exact('D1 ex1 |v|', sp.sqrt(n2sq(v1)), 7)
c.exact('D1 ex1 cos', R(dot(u1, v1), 3 * 7), R(20, 21))
c.close('D1 ex1 cos value', 20 / 21, 0.952, 1e-3)
c.close('D1 ex1 angle degrees', np.degrees(np.arccos(20 / 21)), 17.8, 0.05)
# worked example 2: similarity
q = [3, 4]; x1 = [10, 0]; x2 = [2, 3]
c.exact('D1 ex2 q.x1', dot(q, x1), 30); c.exact('D1 ex2 q.x2', dot(q, x2), 18)
c.close('D1 ex2 cos1', 30 / (5 * 10), 0.6); c.close('D1 ex2 cos2', 18 / (5 * np.sqrt(13)), 0.998, 1e-3)
c.true('D1 ex2 rankings differ', 30 > 18 and 0.6 < 18 / (5 * np.sqrt(13)))
# Cauchy-Schwarz and triangle inequality
c.true('D1 CS 20 <= 21', 20 <= 3 * 7)
c.exact('D1 u.(2u)', dot(u1, [2, 4, 4]), 18); c.exact('D1 |u||2u|', 3 * 6, 18)
c.exact('D1 u+v', M(u1) + M(v1), M([3, 5, 8])); c.exact('D1 |u+v|^2', n2sq(M(u1) + M(v1)), 98)
c.close('D1 |u+v|', np.sqrt(98), 9.899, 1e-3); c.true('D1 triangle', np.sqrt(98) <= 10)
# worked example 3: norms of z
z = np.array([-2, 0, 5, 0, -1, 4], dtype=float)
c.true('D1 ex3 l0', np.count_nonzero(z) == 4)
c.close('D1 ex3 l1', np.linalg.norm(z, 1), 12); c.close('D1 ex3 l2^2', np.linalg.norm(z) ** 2, 46)
c.close('D1 ex3 l2', np.linalg.norm(z), 6.782, 1e-3); c.close('D1 ex3 linf', np.linalg.norm(z, np.inf), 5)
c.true('D1 ex3 chain', 5 <= np.linalg.norm(z) <= 12)
c.close('D1 ex3 sqrt(l0)*l2', 2 * np.linalg.norm(z), 13.56, 1e-2); c.true('D1 ex3 l1 <= sqrt(l0) l2', 12 <= 2 * np.linalg.norm(z))
c.true('D1 l0 of 2z', np.count_nonzero(2 * z) == np.count_nonzero(z))
# sparsity on the line x + 2y = 4
xs = np.linspace(-6, 10, 160001); ys = (4 - xs) / 2
l1 = np.abs(xs) + np.abs(ys); i = l1.argmin()
c.close('D1 min l1 point x', xs[i], 0, 1e-3); c.close('D1 min l1 value', l1[i], 2, 1e-3)
l2 = np.hypot(xs, ys); j = l2.argmin()
c.close('D1 min l2 point', [xs[j], ys[j]], [0.8, 1.6], 1e-3); c.close('D1 min l2 value^2', l2[j] ** 2, 3.2, 1e-6)
c.close('D1 l1 of (0.8,1.6)', 0.8 + 1.6, 2.4)
# practice
pv = np.array([3, -1, 0, -2, 0, 2.0])
c.true('D1 A1 l0', np.count_nonzero(pv) == 4); c.close('D1 A1 l1', np.linalg.norm(pv, 1), 8)
c.close('D1 A1 l2^2', np.linalg.norm(pv) ** 2, 18); c.close('D1 A1 l2', np.linalg.norm(pv), 4.243, 1e-3)
c.close('D1 A1 linf', np.linalg.norm(pv, np.inf), 3)
a, b = [1, -1, 2], [2, 0, 1]
c.exact('D1 A2 dot', dot(a, b), 4); c.exact('D1 A2 |a|^2', n2sq(a), 6); c.exact('D1 A2 |b|^2', n2sq(b), 5)
c.close('D1 A2 cos', 4 / np.sqrt(30), 0.730, 1e-3); c.close('D1 A2 angle', np.degrees(np.arccos(4 / np.sqrt(30))), 43.1, 0.05)
c.close('D1 A2 sqrt30', np.sqrt(30), 5.477, 1e-3)
t = sp.symbols('t')
c.exact('D1 B1 t', sp.solve(dot([t, 2, -1], [3, 1, 5]), t)[0], 1)
c.exact('D1 B1 check', dot([1, 2, -1], [3, 1, 5]), 0)
c.exact('D1 B1 |(2,-3,6)|^2', n2sq([2, -3, 6]), 49)
c.exact('D1 B1 unit squared length', n2sq([R(2, 7), R(-3, 7), R(6, 7)]), 1)
uu, vv = M([R(3, 5), R(4, 5)]), M([1, 0])
c.exact('D1 C1 cos', dot(uu, vv), R(3, 5)); c.exact('D1 C1 formula', 2 - 2 * R(3, 5), R(4, 5))
c.exact('D1 C1 direct', n2sq(uu - vv), R(4, 5)); c.exact('D1 C1 u-v', uu - vv, M([R(-2, 5), R(4, 5)]))
c.exact('D1 D1 u.v', dot([3, 4], [5, 12]), 63); c.exact('D1 D1 sum of norms', 5 + 13, 18)
c.close('D1 D1 wrong value', 63 / 18, 3.5); c.close('D1 D1 correct cos', 63 / 65, 0.969, 1e-3)
c.exact('D1 D1 |u||v|', 5 * 13, 65)
qq = [1, 0, 2]; ks = [[2, 1, 0], [0, 3, 1], [1, 1, 1]]
c.true('D1 E1 dots', [dot(qq, k) for k in ks] == [2, 2, 3])
cs = [dot(qq, k) / np.sqrt(float(n2sq(qq)) * float(n2sq(k))) for k in ks]
c.close('D1 E1 cosines', cs, [0.4, 2 / np.sqrt(50), 3 / np.sqrt(15)])
c.close('D1 E1 cos values', cs, [0.4, 0.283, 0.775], 1e-3)
c.true('D1 E1 cosine ranking k3,k1,k2', list(np.argsort(cs)[::-1]) == [2, 0, 1])
c.exact('D1 self-test 1', dot([1, -3, 2], [4, 1, -2]), -3)
xx = np.array([3, -4.0]); c.close('D1 self-test 3', [np.linalg.norm(xx, 1), np.linalg.norm(xx), np.linalg.norm(xx, np.inf)], [7, 5, 4])
c.close('D1 teacher (1,1,1,1) norms', [np.linalg.norm(np.ones(4), 1), np.linalg.norm(np.ones(4)), np.linalg.norm(np.ones(4), np.inf)], [4, 2, 1])
# figure geometry
c.exact('D1 figure line point', dot([1, 2], [0, 2]), 4)

# ---- Day 2: matrices as maps, row and column pictures
A = M([[1, -1], [2, 1], [0, 3]]); x = M([4, -2])
c.exact('D2 Ax by rows', A * x, M([6, 6, -6]))
c.exact('D2 Ax by columns', 4 * A[:, 0] - 2 * A[:, 1], M([6, 6, -6]))
c.exact('D2 column combo parts', 4 * A[:, 0], M([4, 8, 0])); c.exact('D2 column combo parts 2', -2 * A[:, 1], M([2, -2, -6]))
th = sp.pi / 3
Rm = M([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
c.exact('D2 R60', Rm, M([[R(1, 2), -sp.sqrt(3) / 2], [sp.sqrt(3) / 2, R(1, 2)]]))
c.exact('D2 R60 (2,0)', Rm * M([2, 0]), M([1, sp.sqrt(3)]))
c.exact('D2 R60 length^2', n2sq(Rm * M([2, 0])), 4)
c.exact('D2 R60 det', sp.simplify(Rm.det()), 1)
c.exact('D2 ex2 map', M([[2, -1], [1, 3]]) * M([3, -2]), M([8, -3]))
c.exact('D2 ex2 combo', 3 * M([2, 1]) - 2 * M([-1, 3]), M([8, -3]))
shear = M([[1, 1], [0, 1]]); c.exact('D2 shear e2', shear * M([0, 1]), M([1, 1])); c.exact('D2 shear det', shear.det(), 1)
c.exact('D2 diag(2,3) det', M([[2, 0], [0, 3]]).det(), 6); c.exact('D2 reflection det', M([[1, 0], [0, -1]]).det(), -1)
# determinant derivation: a1 . n = 0, a2 . n = ad - bc
a_, b_, c_, d_ = sp.symbols('a b c d')
c.exact('D2 perp vector', dot([a_, c_], [-c_, a_]), 0); c.exact('D2 a2.n', dot([b_, d_], [-c_, a_]), a_ * d_ - b_ * c_)
c.exact('D2 |n|^2 = |a1|^2', n2sq([-c_, a_]), n2sq([a_, c_]))
B = M([[1, 1], [-1, 2]])
c.exact('D2 B det', B.det(), 3); c.exact('D2 B e1', B * M([1, 0]), M([1, -1])); c.exact('D2 B e2', B * M([0, 1]), M([1, 2]))
c.exact('D2 B inverse', B.inv(), M([[2, -1], [1, 1]]) / 3); c.exact('D2 B B^-1', B * (M([[2, -1], [1, 1]]) / 3), sp.eye(2))
c.exact('D2 singular det', M([[1, 2], [2, 4]]).det(), 0)
# unit square image area by the shoelace formula (figure data)
P = [(0, 0), (1, -1), (2, 1), (1, 2)]
shoe = sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4)) / 2
c.close('D2 figure parallelogram area (shoelace)', abs(shoe), 3)
S_ = M([[1, -1], [2, 1]]); b = M([-1, 7])
c.exact('D2 system solution', S_.LUsolve(b), M([2, 3]))
c.exact('D2 row 1', 2 - 3, -1); c.exact('D2 row 2', 2 * 2 + 3, 7)
c.exact('D2 column picture', 2 * M([1, 2]) + 3 * M([-1, 1]), b)
c.exact('D2 2a1', 2 * M([1, 2]), M([2, 4])); c.exact('D2 3a2', 3 * M([-1, 1]), M([-3, 3]))
c.exact('D2 S det', S_.det(), 3); c.exact('D2 S inverse', S_.inv(), M([[1, 1], [-2, 1]]) / 3)
c.exact('D2 S inverse times b', S_.inv() * b, M([2, 3]))
Ssing = M([[1, 2], [2, 4]])
c.true('D2 singular: b=(3,6) consistent', Ssing.row_join(M([3, 6])).rank() == Ssing.rank())
c.true('D2 singular: b=(3,5) inconsistent', Ssing.row_join(M([3, 5])).rank() > Ssing.rank())
# practice
A1 = M([[2, -1, 0], [1, 3, 1]]); x1 = M([1, -2, 4])
c.exact('D2 A1 rows', A1 * x1, M([4, -1]))
c.exact('D2 A1 columns', 1 * A1[:, 0] - 2 * A1[:, 1] + 4 * A1[:, 2], M([4, -1]))
R45 = M([[sp.cos(sp.pi / 4), -sp.sin(sp.pi / 4)], [sp.sin(sp.pi / 4), sp.cos(sp.pi / 4)]])
c.exact('D2 A2 R45', R45, M([[1, -1], [1, 1]]) / sp.sqrt(2))
c.exact('D2 A2 image', sp.simplify(R45 * M([sp.sqrt(2), 0])), M([1, 1]))
c.exact('D2 A2 lengths', n2sq(R45 * M([sp.sqrt(2), 0])), 2); c.exact('D2 A2 det', sp.simplify(R45.det()), 1)
c.exact('D2 B1 det', M([[3, 1], [1, 2]]).det(), 5); c.exact('D2 B1 triangle', R(5, 2), R(5, 2))
c.exact('D2 B1 singular det', M([[2, 4], [1, 2]]).det(), 0)
A_ = M([[1, 2], [3, -1]])
c.exact('D2 B2 solution', A_.LUsolve(M([5, 1])), M([1, 2])); c.exact('D2 B2 rows', [1 + 4, 3 - 2], [5, 1])
c.exact('D2 B2 column', 1 * M([1, 3]) + 2 * M([2, -1]), M([5, 1])); c.exact('D2 B2 det', A_.det(), -7)
c.exact('D2 B2 inverse', A_.inv(), M([[-1, -2], [-3, 1]]) / (-7)); c.exact('D2 B2 inv b', A_.inv() * M([5, 1]), M([1, 2]))
T = M([[2, 1], [3, -1]])
c.exact('D2 C1 T(1,1)', T * M([1, 1]), M([3, 2])); c.exact('D2 C1 T(1,-1)', T * M([1, -1]), M([1, 4]))
c.exact('D2 C1 Te1', (M([3, 2]) + M([1, 4])) / 2, M([2, 3])); c.exact('D2 C1 Te2', (M([3, 2]) - M([1, 4])) / 2, M([1, -1]))
c.exact('D2 D1 correct', M([[1, 2], [3, 4]]) * M([5, 6]), M([17, 39]))
c.exact('D2 D1 student', M([1 * 5 + 3 * 6, 2 * 5 + 4 * 6]), M([23, 34]))
c.exact('D2 D1 student on e1', M([1 * 1 + 3 * 0, 2 * 1 + 4 * 0]), M([1, 2])); c.exact('D2 D1 true A e1', M([[1, 2], [3, 4]]) * M([1, 0]), M([1, 3]))
X = M([[1, 2], [3, 0], [-1, 1]]); qv = M([2, 1])
c.exact('D2 E1 Xq', X * qv, M([4, 6, -1])); c.exact('D2 E1 columns', 2 * X[:, 0] + 1 * X[:, 1], M([4, 6, -1]))
c.exact('D2 self-test 2 matrix', M([[0, -1], [1, 0]]) * M([1, 0]), M([0, 1]))
c.exact('D2 self-test 3a', M([[2, 0], [0, 3]]).det(), 6); c.exact('D2 self-test 3b', M([[2, 4], [1, 2]]).det(), 0)
c.exact('D2 shear k=2 det', M([[1, 2], [0, 1]]).det(), 1)

# ---- Day 3: Gaussian elimination and pivots
def lu_nopivot(Am):
    """Return L, U from elimination without row exchanges (exact, sympy)."""
    Am = M(Am); n = Am.shape[0]; L = sp.eye(n); U = Am.copy()
    for j in range(n - 1):
        for i in range(j + 1, n):
            L[i, j] = U[i, j] / U[j, j]
            U[i, :] = U[i, :] - L[i, j] * U[j, :]
    return L, U

A3 = M([[2, 1, 1], [4, 3, 3], [8, 7, 9]]); b3 = M([5, 13, 31])
c.exact('D3 ex1 A x', A3 * M([1, 2, 1]), b3)
L3, U3 = lu_nopivot(A3)
c.exact('D3 ex1 L', L3, M([[1, 0, 0], [2, 1, 0], [4, 3, 1]])); c.exact('D3 ex1 U', U3, M([[2, 1, 1], [0, 1, 1], [0, 0, 2]]))
c.exact('D3 ex1 LU = A', L3 * U3, A3)
aug = A3.row_join(b3)
aug[1, :] = aug[1, :] - 2 * aug[0, :]; aug[2, :] = aug[2, :] - 4 * aug[0, :]
c.exact('D3 ex1 after step 1', aug, M([[2, 1, 1, 5], [0, 1, 1, 3], [0, 3, 5, 11]]))
aug[2, :] = aug[2, :] - 3 * aug[1, :]
c.exact('D3 ex1 after step 2', aug, M([[2, 1, 1, 5], [0, 1, 1, 3], [0, 0, 2, 2]]))
c.exact('D3 ex1 check eq1', 2 * 1 + 2 + 1, 5); c.exact('D3 ex1 check eq2', 4 * 1 + 3 * 2 + 3 * 1, 13); c.exact('D3 ex1 check eq3', 8 + 14 + 9, 31)
E21 = M([[1, 0, 0], [-2, 1, 0], [0, 0, 1]]); E31 = M([[1, 0, 0], [0, 1, 0], [-4, 0, 1]]); E32 = M([[1, 0, 0], [0, 1, 0], [0, -3, 1]])
c.exact('D3 E32 E31 E21 A = U', E32 * E31 * E21 * A3, U3)
c.exact('D3 product E mixed', E32 * E31 * E21, M([[1, 0, 0], [-2, 1, 0], [2, -3, 1]]))
c.exact('D3 corner entry', -4 + (-3) * (-2), 2)
c.exact('D3 inverses give L', E21.inv() * E31.inv() * E32.inv(), L3)
c.exact('D3 E inverses sign flip', [E21.inv()[1, 0], E31.inv()[2, 0], E32.inv()[2, 1]], [2, 4, 3])
c.true('D3 wrong order mixes', (E32.inv() * E31.inv() * E21.inv()) != L3)
c.exact('D3 row 3 of LU', 4 * M([[2, 1, 1]]) + 3 * M([[0, 1, 1]]) + M([[0, 0, 2]]), M([[8, 7, 9]]))
c.exact('D3 y = (5,3,2)', L3.LUsolve(b3), M([5, 3, 2])); c.exact('D3 U x = y', U3.LUsolve(M([5, 3, 2])), M([1, 2, 1]))
c.exact('D3 det = product of pivots', A3.det(), 2 * 1 * 2); c.exact('D3 det value', A3.det(), 4)
# row exchange example
Ax_ = M([[0, 2, 1], [1, 1, 1], [2, 3, 1]]); bx = M([4, 4, 7])
c.exact('D3 exchange solution', Ax_.LUsolve(bx), M([1, 1, 2]))
Pm = M([[0, 1, 0], [1, 0, 0], [0, 0, 1]]); PA = Pm * Ax_
Lx, Ux = lu_nopivot(PA)
c.exact('D3 exchange L', Lx, M([[1, 0, 0], [0, 1, 0], [2, R(1, 2), 1]]))
c.exact('D3 exchange U', Ux, M([[1, 1, 1], [0, 2, 1], [0, 0, R(-3, 2)]])); c.exact('D3 PA = LU', Lx * Ux, PA)
rows = M([[1, 1, 1, 4], [0, 2, 1, 4], [2, 3, 1, 7]])
rows[2, :] = rows[2, :] - 2 * rows[0, :]; c.exact('D3 exchange after R3-2R1', rows, M([[1, 1, 1, 4], [0, 2, 1, 4], [0, 1, -1, -1]]))
rows[2, :] = rows[2, :] - R(1, 2) * rows[1, :]; c.exact('D3 exchange after R3-R2/2', rows, M([[1, 1, 1, 4], [0, 2, 1, 4], [0, 0, R(-3, 2), -3]]))
# singular example
Asg = M([[1, 1, 1], [2, 2, 3], [3, 3, 4]])
c.exact('D3 singular det', Asg.det(), 0); c.true('D3 singular rank', Asg.rank() == 2)
for bb, ok in ((M([3, 8, 11]), True), (M([3, 8, 12]), False)):
    c.true('D3 singular consistency for b=%s' % list(bb), (Asg.row_join(bb).rank() == Asg.rank()) == ok)
tt = sp.symbols('t')
c.exact('D3 singular family', Asg * M([1 - tt, tt, 2]), M([3, 8, 11]))
c.exact('D3 singular t=0', Asg * M([1, 0, 2]), M([3, 8, 11]))
ag = Asg.row_join(M([3, 8, 'b']).subs('b', sp.Symbol('b3')))
ag[1, :] = ag[1, :] - 2 * ag[0, :]; ag[2, :] = ag[2, :] - 3 * ag[0, :]
c.exact('D3 singular rows 2,3', ag[1:, :], M([[0, 0, 1, 2], [0, 0, 1, sp.Symbol('b3') - 9]]))
ag[2, :] = ag[2, :] - ag[1, :]; c.exact('D3 singular last row', ag[2, :], M([[0, 0, 0, sp.Symbol('b3') - 11]]))
c.exact('D3 b3=12 gives 0=1', 12 - 11, 1)
# practice
c.exact('D3 A1 solution', M([[2, 3], [4, 5]]).LUsolve(M([8, 14])), M([1, 2]))
La, Ua = lu_nopivot([[2, 3], [4, 5]]); c.exact('D3 A1 pivots', [Ua[0, 0], Ua[1, 1]], [2, -1]); c.exact('D3 A1 multiplier', La[1, 0], 2)
c.exact('D3 A1 check', [2 * 1 + 3 * 2, 4 * 1 + 5 * 2], [8, 14])
Aa2 = M([[1, 1, 1], [2, 3, 1], [1, 2, 4]]); ba2 = M([6, 11, 17])
c.exact('D3 A2 solution', Aa2.LUsolve(ba2), M([1, 2, 3])); L2, U2 = lu_nopivot(Aa2)
c.exact('D3 A2 L', L2, M([[1, 0, 0], [2, 1, 0], [1, 1, 1]])); c.exact('D3 A2 U', U2, M([[1, 1, 1], [0, 1, -1], [0, 0, 4]]))
c.exact('D3 A2 LU', L2 * U2, Aa2); c.exact('D3 A2 row 3 of LU', 1 * M([[1, 1, 1]]) + M([[0, 1, -1]]) + M([[0, 0, 4]]), M([[1, 2, 4]]))
c.exact('D3 A2 step values', [Aa2[1, :] - 2 * Aa2[0, :], Aa2[2, :] - Aa2[0, :]], [M([[0, 1, -1]]), M([[0, 1, 3]])])
c.exact('D3 A2 reduced rhs', [11 - 2 * 6, 17 - 6, (17 - 6) - (11 - 12)], [-1, 11, 12])
Bb = M([[0, 3, 1], [1, 1, 1], [1, 2, 3]]); bb_ = M([7, 4, 9])
c.exact('D3 B1 solution', Bb.LUsolve(bb_), M([R(3, 5), R(9, 5), R(8, 5)]))
Lb, Ub = lu_nopivot(Pm * Bb)
c.exact('D3 B1 pivots', [Ub[0, 0], Ub[1, 1], Ub[2, 2]], [1, 3, R(5, 3)]); c.exact('D3 B1 multipliers', [Lb[1, 0], Lb[2, 0], Lb[2, 1]], [0, 1, R(1, 3)])
c.exact('D3 B1 reduced rhs', [9 - 4, 5 - R(7, 3)], [5, R(8, 3)])
c.exact('D3 B1 check', [3 * R(9, 5) + R(8, 5), R(3, 5) + R(9, 5) + R(8, 5), R(3, 5) + 2 * R(9, 5) + 3 * R(8, 5)], [7, 4, 9])
kk = sp.symbols('k'); Lk, Uk = lu_nopivot([[1, 2], [3, kk]])
c.exact('D3 C1 second pivot', Uk[1, 1], kk - 6); c.exact('D3 C1 k=6 consistent b=(1,3)', M([[1, 2], [3, 6]]).row_join(M([1, 3])).rank(), 1)
c.exact('D3 C1 k=6 inconsistent b=(1,4)', M([[1, 2], [3, 6]]).row_join(M([1, 4])).rank(), 2)
tp = sp.symbols('t'); c.exact('D3 C1 family', M([[1, 2], [3, 6]]) * M([1 - 2 * tp, tp]), M([1, 3]))
c.exact('D3 D1 wrong substitution', 3 * 11 + 4 * (-3), 21); c.exact('D3 D1 correct rhs', 11 - 3 * 5, -4)
c.exact('D3 D1 solution', M([[1, 2], [3, 4]]).LUsolve(M([5, 11])), M([1, 2]))
Ae = M([[2, 1], [6, 5]]); Le, Ue = lu_nopivot(Ae)
c.exact('D3 E1 L', Le, M([[1, 0], [3, 1]])); c.exact('D3 E1 U', Ue, M([[2, 1], [0, 2]])); c.exact('D3 E1 LU', Le * Ue, Ae)
c.exact('D3 E1 b1 y', Le.LUsolve(M([3, 13])), M([3, 4])); c.exact('D3 E1 b1 x', Ue.LUsolve(M([3, 4])), M([R(1, 2), 2]))
c.exact('D3 E1 b1 check', Ae * M([R(1, 2), 2]), M([3, 13]))
c.exact('D3 E1 b2 y', Le.LUsolve(M([1, 3])), M([1, 0])); c.exact('D3 E1 b2 x', Ue.LUsolve(M([1, 0])), M([R(1, 2), 0]))
c.exact('D3 E1 b2 check', Ae * M([R(1, 2), 0]), M([1, 3]))
c.exact('D3 self-test 2', M([[1, 1], [1, 1]]).rank(), 1)
Ag = M([[1, 2, 0], [2, 5, 1], [0, 3, 4]]); Lg, Ug = lu_nopivot(Ag)
c.exact('D3 go-further L', Lg, M([[1, 0, 0], [2, 1, 0], [0, 3, 1]])); c.exact('D3 go-further U', Ug, M([[1, 2, 0], [0, 1, 1], [0, 0, 1]])); c.exact('D3 go-further LU', Lg * Ug, Ag)
# figure data: three cases of two lines
c.exact('D3 fig unique', M([[1, 1], [1, -1]]).LUsolve(M([2, 0])), M([1, 1]))
c.true('D3 fig parallel', M([[1, 1], [1, 1]]).row_join(M([2, 4])).rank() == 2 and M([[1, 1], [1, 1]]).rank() == 1)
c.true('D3 fig coincident', M([[1, 1], [2, 2]]).row_join(M([2, 4])).rank() == 1)

# ---- Day 4: matrix multiplication and operation counts
def ops_dot(n): return 2 * n - 1
def ops_mv(m, n): return m * ops_dot(n)
def ops_mm(m, n, p): return m * p * ops_dot(n)
c.exact('D4 matvec exact 30x40', ops_mv(30, 40), 2370); c.exact('D4 matvec rule 30x40', 2 * 30 * 40, 2400)
c.exact('D4 matmat exact 30x40x10', ops_mm(30, 40, 10), 23700); c.exact('D4 matmat rule', 2 * 30 * 40 * 10, 24000); c.exact('D4 entries', 30 * 10, 300)
# empirical count of operations in a naive product (counts multiplications and additions)
def count_naive(m, n, p):
    mults = adds = 0
    for i in range(m):
        for j in range(p):
            mults += n; adds += n - 1
    return mults + adds
c.exact('D4 naive count 3x4x2', count_naive(3, 4, 2), ops_mm(3, 4, 2)); c.exact('D4 naive count 30x40x10', count_naive(30, 40, 10), 23700)
A_ = M([[1, 2], [3, 4]]); B_ = M([[0, 1], [5, 2]])
c.exact('D4 AB', A_ * B_, M([[10, 5], [20, 11]])); c.exact('D4 BA', B_ * A_, M([[3, 4], [11, 18]]))
c.exact('D4 AB col 1', A_ * B_[:, 0], M([10, 20])); c.exact('D4 AB col 2', A_ * B_[:, 1], M([5, 11]))
o1 = A_[:, 0] * B_[0, :]; o2 = A_[:, 1] * B_[1, :]
c.exact('D4 outer 1', o1, M([[0, 1], [0, 3]])); c.exact('D4 outer 2', o2, M([[10, 4], [20, 8]])); c.exact('D4 outer sum', o1 + o2, A_ * B_)
c.exact('D4 AB row 1', A_[0, :] * B_, M([[10, 5]]))
c.exact('D4 entries by dot', [1 * 0 + 2 * 5, 1 + 4, 0 + 20, 3 + 8], [10, 5, 20, 11])
c.exact('D4 tr AB', (A_ * B_).trace(), 21); c.exact('D4 tr BA', (B_ * A_).trace(), 21)
# associativity checks (random integer matrices, exact)
rs = np.random.default_rng(1)
Am, Bm, Cm = (M(rs.integers(-3, 4, size=s).tolist()) for s in [(3, 4), (4, 2), (2, 5)])
c.exact('D4 associativity', (Am * Bm) * Cm, Am * (Bm * Cm))
# ex1: grouping cost with 300x300
n = 300
c1 = 2 * n ** 3 + 2 * n ** 2; c2 = 2 * 2 * n ** 2
c.exact('D4 ex1 (AB)x', c1, 54180000); c.exact('D4 ex1 A(Bx)', c2, 360000); c.close('D4 ex1 ratio', c1 / c2, 150.5); c.exact('D4 ex1 parts', [2 * n ** 3, 2 * n ** 2], [54000000, 180000])
# attention example
N_, d_ = 2000, 40
c.exact('D4 attn 4N^2 d', 4 * N_ ** 2 * d_, 640000000); c.exact('D4 attn 4 N d^2', 4 * N_ * d_ ** 2, 12800000)
c.exact('D4 attn ratio', R(4 * N_ ** 2 * d_, 4 * N_ * d_ ** 2), 50); c.exact('D4 attn N x N entries', N_ * N_, 4000000); c.exact('D4 attn d x d entries', d_ * d_, 1600)
c.exact('D4 attn step costs', [2 * N_ * d_ * N_, 2 * N_ * N_ * d_, 2 * d_ * N_ * d_, 2 * N_ * d_ * d_], [320000000, 320000000, 6400000, 6400000])
# python block of the lesson
rng = np.random.default_rng(0); N, d = 200, 8
Q, K, V = (rng.standard_normal((N, d)) for _ in range(3))
c.true('D4 attn python equal', np.allclose((Q @ K.T) @ V, Q @ (K.T @ V)))
c.exact('D4 attn python counts', [4 * N ** 2 * d, 4 * N * d ** 2, N // d], [1280000, 51200, 25])
# block multiplication
Ab = M([[1, 0, 2, 1], [0, 1, 1, 3]]); Bb = M([[1, 2], [0, 1], [3, 0], [1, 1]])
A1b, A2b = Ab[:, :2], Ab[:, 2:]; B1b, B2b = Bb[:2, :], Bb[2:, :]
c.exact('D4 block A1', A1b, sp.eye(2)); c.exact('D4 block A2', A2b, M([[2, 1], [1, 3]]))
c.exact('D4 block B1', B1b, M([[1, 2], [0, 1]])); c.exact('D4 block B2', B2b, M([[3, 0], [1, 1]]))
c.exact('D4 block A1B1', A1b * B1b, M([[1, 2], [0, 1]])); c.exact('D4 block A2B2', A2b * B2b, M([[7, 1], [6, 3]]))
c.exact('D4 block sum', A1b * B1b + A2b * B2b, M([[8, 3], [6, 4]])); c.exact('D4 block direct', Ab * Bb, M([[8, 3], [6, 4]]))
c.exact('D4 block entry (1,1)', 1 * 1 + 0 + 2 * 3 + 1 * 1, 8)
# arithmetic intensity
c.close('D4 intensity matvec', 2 * 1000 * 1000 / (1000 * 1000), 2); c.close('D4 intensity matmat n=1000', 2 * 1000 ** 3 / (3 * 1000 ** 2), 666.7, 0.1)
# elimination count
def elim_ops(n): return sum((n - k) * (1 + 2 * (n - k)) for k in range(1, n))
c.true('D4 elimination count about 2n^3/3', abs(elim_ops(1000) / (2 * 1000 ** 3 / 3) - 1) < 0.01)
c.true('D4 elimination vs matmat', abs(elim_ops(1000) / (2 * 1000 ** 3) - 1 / 3) < 0.01)
# practice
c.exact('D4 A1 matvec', 2 * 60 * 25, 3000); c.exact('D4 A1 matmat', 2 * 60 * 25 * 8, 24000); c.exact('D4 A1 entries', 60 * 8, 480); c.exact('D4 A1 entries x cost', 480 * 50, 24000)
Aa = M([[2, 0], [1, 3]]); Ba = M([[1, 4], [2, -1]])
c.exact('D4 A2 AB', Aa * Ba, M([[2, 8], [7, 1]])); c.exact('D4 A2 outer 1', Aa[:, 0] * Ba[0, :], M([[2, 8], [1, 4]]))
c.exact('D4 A2 outer 2', Aa[:, 1] * Ba[1, :], M([[0, 0], [6, -3]])); c.exact('D4 A2 outer sum', Aa[:, 0] * Ba[0, :] + Aa[:, 1] * Ba[1, :], Aa * Ba)
c.exact('D4 A2 entry 21', 1 * 1 + 3 * 2, 7)
m_, n_, p_ = 500, 200, 500
b1 = 2 * m_ * n_ * p_ + 2 * m_ * p_; b2 = 2 * n_ * p_ + 2 * m_ * n_
c.exact('D4 B1 form AB', 2 * m_ * n_ * p_, 100000000); c.exact('D4 B1 apply', 2 * m_ * p_, 500000); c.exact('D4 B1 (AB)x', b1, 100500000)
c.exact('D4 B1 Bx', 2 * n_ * p_, 200000); c.exact('D4 B1 A(Bx) part', 2 * m_ * n_, 200000); c.exact('D4 B1 A(Bx)', b2, 400000); c.close('D4 B1 ratio', b1 / b2, 251.25)
c.exact('D4 C1 full', 2 * 400 * 400, 320000); c.exact('D4 C1 Vx', 2 * 5 * 400, 4000); c.exact('D4 C1 U(Vx)', 2 * 400 * 5, 4000)
c.exact('D4 C1 factored total', 2 * 5 * (400 + 400), 8000); c.exact('D4 C1 ratio', R(320000, 8000), 40)
c.exact('D4 C1 forming UV', 2 * 400 * 5 * 400, 1600000); c.exact('D4 C1 forming vs full', R(1600000, 320000), 5)
c.exact('D4 D1 student', 2 * 30 * 40 + 2 * 40 * 10, 3200); c.exact('D4 D1 correct', 300 * 80, 24000); c.close('D4 D1 ops per entry', 3200 / 300, 10.67, 0.01)
W_ = M([[1, 2, 0, -1], [0, 1, 3, 2]]); xW = M([1, 2, -1, 3])
c.exact('D4 E1 W1x1', W_[:, :2] * xW[:2, :], M([5, 2])); c.exact('D4 E1 W2x2', W_[:, 2:] * xW[2:, :], M([-3, 3]))
c.exact('D4 E1 sum', W_[:, :2] * xW[:2, :] + W_[:, 2:] * xW[2:, :], M([2, 5])); c.exact('D4 E1 direct', W_ * xW, M([2, 5]))
c.exact('D4 self-test 2', 2 * 3 * 4 * 2, 48)
c.exact('D4 go-further outer cost', [2 * 500 + 500, 2 * 500 * 500], [1500, 500000])
# figure data (d=40)
c.exact('D4 figure crossing at N=d', [4 * 40 ** 2 * 40, 4 * 40 * 40 ** 2], [256000, 256000])

# ---- Day 5: subspaces, rank and the four fundamental subspaces
c.exact('D5 plane x+y+z=0 closure', sum(M([1, 2, -3]) + M([4, -1, -3])), 0)
c.exact('D5 e1+e2 xy', 1 * 1, 1)
A5 = M([[1, 3, 0, 2], [2, 6, 1, 7], [1, 3, 1, 5]])
R5, piv5 = A5.rref()
c.exact('D5 ex1 rref', R5, M([[1, 3, 0, 2], [0, 0, 1, 3], [0, 0, 0, 0]])); c.exact('D5 ex1 pivots', list(piv5), [0, 2]); c.exact('D5 ex1 rank', A5.rank(), 2)
r2 = A5[1, :] - 2 * A5[0, :]; r3 = A5[2, :] - A5[0, :]
c.exact('D5 ex1 R2-2R1', r2, M([[0, 0, 1, 3]])); c.exact('D5 ex1 R3-R1', r3, M([[0, 0, 1, 3]])); c.exact('D5 ex1 R3-R2', r3 - r2, M([[0, 0, 0, 0]]))
c.exact('D5 ex1 col2 = 3 col1', A5[:, 1], 3 * A5[:, 0]); c.exact('D5 ex1 col4', A5[:, 3], 2 * A5[:, 0] + 3 * A5[:, 2])
c.exact('D5 ex1 combo 2c1+3c3', 2 * M([1, 2, 1]) + 3 * M([0, 1, 1]), M([2, 7, 5]))
n1, n2 = M([-3, 1, 0, 0]), M([-2, 0, -3, 1])
c.exact('D5 ex1 A n1', A5 * n1, sp.zeros(3, 1)); c.exact('D5 ex1 A n2', A5 * n2, sp.zeros(3, 1))
c.exact('D5 ex1 n2 by hand', -2 * M([1, 2, 1]) - 3 * M([0, 1, 1]) + M([2, 7, 5]), sp.zeros(3, 1))
c.true('D5 ex1 nullspace basis spans same space', sp.Matrix.hstack(n1, n2).rank() == 2 and sp.Matrix.hstack(*A5.nullspace(), n1, n2).rank() == 2)
c.exact('D5 ex1 nullity', len(A5.nullspace()), 2)
sb = M([2, 5, 3])
c.exact('D5 ex1 reduced rhs', [5 - 2 * 2, 3 - 2, (3 - 2) - (5 - 4)], [1, 1, 0])
xp = M([2, 0, 1, 0]); c.exact('D5 ex1 particular', A5 * xp, sb)
ss, tt = sp.symbols('s t'); c.exact('D5 ex1 complete solution', A5 * (xp + ss * n1 + tt * n2), sb)
yl = M([1, -1, 1]); c.exact('D5 ex1 y^T A', (yl.T * A5), sp.zeros(1, 4)); c.exact('D5 ex1 row relation', A5[1, :] - A5[0, :], A5[2, :])
c.exact('D5 ex1 row space basis', [A5.rowspace()[0], A5.rowspace()[1]], [M([[1, 3, 0, 2]]), M([[0, 0, 1, 3]])])
c.exact('D5 ex1 left null dim', len(A5.T.nullspace()), 1); c.exact('D5 ex1 left null vector', A5.T.nullspace()[0], M([1, -1, 1]))
c.exact('D5 ex1 b=(2,5,3) y.b', dot(yl, [2, 5, 3]), 0); c.exact('D5 ex1 b=(1,1,1) y.b', dot(yl, [1, 1, 1]), 1)
c.exact('D5 ex1 A basis columns', [A5[:, 0], A5[:, 2]], [M([1, 2, 1]), M([0, 1, 1])])
c.exact('D5 ex1 dims', [A5.rank(), 4 - A5.rank(), A5.rank(), 3 - A5.rank()], [2, 2, 2, 1])
# orthogonality: row space vs null space, column space vs left null space
c.exact('D5 ex1 rowspace . null', M([[1, 3, 0, 2], [0, 0, 1, 3]]) * sp.Matrix.hstack(n1, n2), sp.zeros(2, 2))
c.exact('D5 ex1 colspace . leftnull', M([[1, 2, 1], [0, 1, 1]]) * yl, sp.zeros(2, 1))
# pivot columns of R are not in the column space of A
c.true('D5 R pivot col not in C(A)', sp.Matrix.hstack(A5[:, 0], A5[:, 2], R5[:, 0]).rank() == 3 or sp.Matrix.hstack(A5[:, 0], A5[:, 2], R5[:, 2]).rank() == 3)
# worked example 2
A6 = M([[1, 0], [0, 1], [1, 2]])
c.exact('D5 ex2 rank', A6.rank(), 2); c.exact('D5 ex2 nullspace empty', len(A6.nullspace()), 0)
y6 = M([1, 2, -1]); c.exact('D5 ex2 y^T A', y6.T * A6, sp.zeros(1, 2)); c.exact('D5 ex2 left null vector', A6.T.nullspace()[0] * (-1) if A6.T.nullspace()[0][0] < 0 else A6.T.nullspace()[0], y6)
c.exact('D5 ex2 columns on plane z=x+2y', [1 - (1 * 1 + 2 * 0), 2 - (0 + 2 * 1)], [0, 0])
c.exact('D5 ex2 y.b (1,1,1)', dot(y6, [1, 1, 1]), 2); c.exact('D5 ex2 y.b (1,1,3)', dot(y6, [1, 1, 3]), 0)
c.exact('D5 ex2 solution', A6 * M([1, 1]), M([1, 1, 3])); c.exact('D5 ex2 unique', A6.row_join(M([1, 1, 3])).rank(), 2)
c.true('D5 ex2 (1,1,1) unreachable', A6.row_join(M([1, 1, 1])).rank() == 3)
c.exact('D5 ex2 col dots', [dot(y6, [1, 0, 1]), dot(y6, [0, 1, 2])], [0, 0])
# practice
c.exact('D5 A1 (ii) e1+e2', 1 * 1, 1); c.exact('D5 A1 (iii) origin', 0 - (2 * 0 + 1), -1)
B5 = M([[1, 1, 2], [2, 3, 5], [1, 2, 3]]); RB, pB = B5.rref()
c.exact('D5 A2 rref', RB, M([[1, 0, 1], [0, 1, 1], [0, 0, 0]])); c.exact('D5 A2 rank', B5.rank(), 2); c.exact('D5 A2 pivots', list(pB), [0, 1])
c.exact('D5 A2 null', B5 * M([-1, -1, 1]), sp.zeros(3, 1)); c.exact('D5 A2 null by hand', [-1 - 1 + 2, -2 - 3 + 5, -1 - 2 + 3], [0, 0, 0])
c.exact('D5 A2 left null', M([1, -1, 1]).T * B5, sp.zeros(1, 3)); c.exact('D5 A2 nullity', len(B5.nullspace()), 1)
c.exact('D5 A2 steps', [B5[1, :] - 2 * B5[0, :], B5[2, :] - B5[0, :]], [M([[0, 1, 1]]), M([[0, 1, 1]])])
for (m, n, r, ans) in [(4, 6, 3, [3, 1, 3, 3]), (5, 3, 3, [3, 2, 3, 0]), (3, 3, 3, [3, 0, 3, 0])]:
    c.exact('D5 B1 dims %dx%d' % (m, n), [r, m - r, r, n - r], ans)
c.exact('D5 B1 sums', [3 + 1, 3 + 3, 3 + 2, 3 + 0], [4, 6, 5, 3])
c.exact('D5 B2 y.(1,1,1)', dot(yl, [1, 1, 1]), 1); c.exact('D5 B2 y.(1,3,2)', dot(yl, [1, 3, 2]), 0)
c.exact('D5 B2 reduced rhs', [3 - 2 * 1, 2 - 1, 1 - 1], [1, 1, 0]); xb = M([1, 0, 1, 0]); c.exact('D5 B2 particular', A5 * xb, M([1, 3, 2]))
c.exact('D5 B2 complete', A5 * (xb + ss * n1 + tt * n2), M([1, 3, 2]))
u5, v5 = M([1, 2, 3]), M([2, -1, 0, 1]); A7 = u5 * v5.T
c.exact('D5 C1 rank', A7.rank(), 1); c.exact('D5 C1 null dim', len(A7.nullspace()), 3); c.exact('D5 C1 left null dim', len(A7.T.nullspace()), 2)
for x_ in ([1, 2, 0, 0], [0, 0, 1, 0], [0, 1, 0, 1]):
    c.exact('D5 C1 null vector %s' % x_, A7 * M(x_), sp.zeros(3, 1))
c.true('D5 C1 null vectors independent', sp.Matrix.hstack(M([1, 2, 0, 0]), M([0, 0, 1, 0]), M([0, 1, 0, 1])).rank() == 3)
for y_ in ([-2, 1, 0], [-3, 0, 1]):
    c.exact('D5 C1 left null %s' % y_, M(y_).T * A7, sp.zeros(1, 4)); c.exact('D5 C1 u.y %s' % y_, dot(u5, y_), 0)
c.exact('D5 C1 v.x', [dot(v5, [1, 2, 0, 0]), dot(v5, [0, 0, 1, 0]), dot(v5, [0, 1, 0, 1])], [0, 0, 0])
A8 = M([[1, 2], [2, 4]])
c.exact('D5 D1 rank', A8.rank(), 1); c.exact('D5 D1 A(2,-1)', A8 * M([2, -1]), sp.zeros(2, 1)); c.exact('D5 D1 nullity', len(A8.nullspace()), 1)
W5 = M([[1, 0, 1], [0, 1, 1], [1, 1, 2]])
c.exact('D5 E1 rank', W5.rank(), 2); c.exact('D5 E1 null', W5 * M([1, 1, -1]), sp.zeros(3, 1)); c.exact('D5 E1 left null', M([1, 1, -1]).T * W5, sp.zeros(1, 3))
c.exact('D5 E1 (1,2,3)', dot([1, 1, -1], [1, 2, 3]), 0); c.exact('D5 E1 x', W5 * M([1, 2, 0]), M([1, 2, 3])); c.exact('D5 E1 (1,1,1)', dot([1, 1, -1], [1, 1, 1]), 1)
c.exact('D5 E1 col3', W5[:, 2], W5[:, 0] + W5[:, 1])
c.exact('D5 self-test 2', [4, 5 - 4, 4, 8 - 4], [4, 1, 4, 4]); c.exact('D5 self-test 4', [7 - 4, 4], [3, 4])
c.exact('D5 self-test 1', -1 * 1, -1)
# low-rank storage claim in 'Why it matters' (r(m+n) numbers instead of mn)
c.exact('D5 low-rank storage example', [8 * (1000 + 1000), 1000 * 1000], [16000, 1000000])
c.exact('D5 N(A^T A) = N(A) example', (A5.T * A5).nullspace()[0].rank(), 1)
c.true('D5 N(A^T A) = N(A)', sp.Matrix.hstack(*(A5.T * A5).nullspace()).rank() == 2 and (A5 * sp.Matrix.hstack(*(A5.T * A5).nullspace())).is_zero_matrix)

# ---- Day 6: checkpoint (marking scheme, bridge problem, cumulative review)
wv = np.array([1, -2, 2.0])
c.close('D6 a l1', np.linalg.norm(wv, 1), 5); c.close('D6 a l2', np.linalg.norm(wv), 3); c.close('D6 a linf', np.linalg.norm(wv, np.inf), 2)
c.exact('D6 a sum of squares', 1 + 4 + 4, 9); c.true('D6 a order', 2 <= 3 <= 5)
Ab6 = M([[1, 1], [2, -1]]); bb6 = M([3, 0])
c.exact('D6 b solution', Ab6.LUsolve(bb6), M([1, 2])); L6, U6 = lu_nopivot(Ab6)
c.exact('D6 b multiplier', L6[1, 0], 2); c.exact('D6 b reduced row', U6[1, :], M([[0, -3]])); c.exact('D6 b reduced rhs', 0 - 2 * 3, -6)
c.exact('D6 b pivots', [U6[0, 0], U6[1, 1]], [1, -3]); c.exact('D6 b checks', [1 + 2, 2 * 1 - 2], [3, 0])
c.exact('D6 c rule', 2 * 50 * 200, 20000); c.exact('D6 c exact', ops_mv(50, 200), 19950); c.exact('D6 c per entry', [200, 199, 2 * 200], [200, 199, 400]); c.exact('D6 c per entry x m', 50 * 400, 20000)
A9 = M([[1, 2], [2, 4], [3, 6]])
c.exact('D6 d rank', A9.rank(), 1); c.exact('D6 d rref', A9.rref()[0], M([[1, 2], [0, 0], [0, 0]]))
c.exact('D6 d null dim', len(A9.nullspace()), 1); c.exact('D6 d null dim rule', 2 - A9.rank(), 1)
c.exact('D6 d null vector', A9 * M([-2, 1]), sp.zeros(3, 1)); c.exact('D6 d by hand', [-2 + 2, -4 + 4, -6 + 6], [0, 0, 0])
c.exact('D6 d left null dim', len(A9.T.nullspace()), 2); c.exact('D6 d left null rule', 3 - A9.rank(), 2)
c.exact('D6 marks total', 4 + 5 + 5 + 6, 20)
c.exact('D6 secure thresholds', [int(sp.ceiling(R(3, 4) * m)) for m in (4, 5, 5, 6)], [3, 4, 4, 5])
# bridge problem
Ab = M([[2, 1, 0], [1, 3, 1]]); xb = M([1, 2, 3])
c.exact('D6 bridge Ax', Ab * xb, M([4, 10])); c.exact('D6 bridge sum of Ax', sum(Ab * xb), 14)
c.exact('D6 bridge column sums', Ab.T * M([1, 1]), M([3, 4, 1])); c.exact('D6 bridge dot', dot(Ab.T * M([1, 1]), xb), 14)
c.exact('D6 bridge identity', (M([1, 1]).T * (Ab * xb))[0], ((Ab.T * M([1, 1])).T * xb)[0])
nn = sp.symbols('n', positive=True); ii = sp.symbols('i', integer=True, positive=True)
c.exact('D6 bridge sum of 2i-1 = n^2', sp.summation(2 * ii - 1, (ii, 1, nn)), nn ** 2)
c.exact('D6 bridge row cost', (60 - 1) + (60 - 1) + 1, 2 * 60 - 1); c.exact('D6 bridge n=60', sum(2 * k - 1 for k in range(1, 61)), 3600)
c.exact('D6 bridge full matvec', 2 * 60 * 60, 7200); c.exact('D6 bridge half', R(3600, 7200), R(1, 2))
c.exact('D6 bridge algebra', 2 * R(60 * 61, 2) - 60, 3600)
# forward substitution op count measured on a real loop
def fwd_ops(n):
    ops = 0
    for i in range(n):
        ops += 2 * i + 1
    return ops
c.exact('D6 bridge loop count', fwd_ops(60), 3600)
# cumulative review (Week 1)
xs_ = sp.symbols('x'); ys_ = sp.symbols('y')
c.exact('D6 R1 inverse', sp.solve(sp.Eq(ys_, 3 * xs_ - 5), xs_)[0], (ys_ + 5) / 3); c.exact('D6 R1 f^-1(f(x))', ((3 * xs_ - 5) + 5) / 3, xs_)
c.exact('D6 R2 doubling', 2 * (2 * nn) ** 3 / (2 * nn ** 3), 8); c.exact('D6 R2 n', 10 ** 4, sp.cbrt(10 ** 12)); c.exact('D6 R2 cost at 1e4', 2 * 10 ** 12, 2 * (10 ** 4) ** 3)
c.close('D6 R2 log10 n', np.log10(1e4), 4); c.close('D6 R2 ln', np.log(1e4), 4 * np.log(10))
c.exact('D6 R3 cos120', sp.cos(2 * sp.pi / 3), R(-1, 2)); c.exact('D6 R3 sin120', sp.sin(2 * sp.pi / 3), sp.sqrt(3) / 2)
c.exact('D6 R3 dot', dot([sp.cos(2 * sp.pi / 3), sp.sin(2 * sp.pi / 3)], [1, 0]), R(-1, 2))
c.exact('D6 R4 double sum', sum(i + j for i in range(1, 5) for j in range(1, 4)), 54); c.exact('D6 R4 by parts', 3 * 10 + 4 * 6, 54)
c.exact('D6 R4 geometric', sum(2 ** k for k in range(10)), 1023); c.exact('D6 R4 formula', R(2 ** 10 - 1, 2 - 1), 1023)
z6 = sp.expand((1 + 2 * sp.I) * (3 - sp.I)); c.exact('D6 R5 product', z6, 5 + 5 * sp.I)
c.exact('D6 R5 moduli', [sp.Abs(1 + 2 * sp.I) ** 2, sp.Abs(3 - sp.I) ** 2, sp.Abs(z6) ** 2], [5, 10, 50]); c.exact('D6 R5 product of moduli', sp.sqrt(5) * sp.sqrt(10), 5 * sp.sqrt(2))
x6, y6_ = sp.symbols('x y')
c.true('D6 R6 intersection', sp.solve([x6 + y6_, x6 - y6_], [x6, y6_]) == {x6: 0, y6_: 0})
c.exact('D6 R6 sum (1,-1)+(1,1)', M([1, -1]) + M([1, 1]), M([2, 0])); c.true('D6 R6 (2,0) in neither', (2 + 0 != 0) and (2 - 0 != 0))
c.exact('D6 R6 (1,-1) in S', 1 + (-1), 0); c.exact('D6 R6 (1,1) in T', 1 - 1, 0)
# ---- Teaching guide
c.exact('GUIDE prereq 1', sp.solve(2 * xs_ + 3 - 11, xs_)[0], 4); c.exact('GUIDE prereq 2', sp.expand((xs_ + ys_) ** 2), xs_ ** 2 + 2 * xs_ * ys_ + ys_ ** 2)
c.exact('GUIDE prereq 3', sum(i ** 2 for i in range(1, 5)), 30); c.exact('GUIDE prereq 4a', [sp.cos(sp.pi / 3), sp.sin(sp.pi / 3)], [R(1, 2), sp.sqrt(3) / 2])
c.exact('GUIDE prereq 4b', sp.sqrt(9 + 16), 5); c.true('GUIDE prereq 5', sp.solve([x6 + y6_ - 5, x6 - y6_ - 1], [x6, y6_]) == {x6: 3, y6_: 2})
c.close('GUIDE video times', [49 * 60 + 21 + 14 * 60 + 5, 39 * 60 + 49 + 10 * 60 + 59, 47 * 60 + 42 + 10 * 60 + 18], [63 * 60 + 26, 50 * 60 + 48, 58 * 60])
c.exact('GUIDE day 4 and 5 video totals', [46 * 60 + 49 + 6 * 60 + 16, 49 * 60 + 20 + 10 * 60 + 45], [53 * 60 + 5, 60 * 60 + 5])
c.exact('GUIDE marks', [4, 5, 5, 6], [4, 5, 5, 6]); c.exact('GUIDE thresholds 16 of 20', R(16, 20), R(4, 5))
c.true('GUIDE l-infinity <= l2 <= l1 for (1,1,1,1)', [np.linalg.norm(np.ones(4), 1), np.linalg.norm(np.ones(4)), np.linalg.norm(np.ones(4), np.inf)] == [4, 2, 1])

# ---- Formal layer (Days 1-5), reference sheet and lab
import os, re, subprocess, sys
WEEK = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'docs', 'weeks', 'week-02-linear-algebra-i')
# numbering: one counter, in reading order, Days 1-5, and the reference sheet lists every item
items = []
for k, fn in enumerate(sorted(x for x in os.listdir(WEEK) if re.match(r'day-[1-5]-', x)), 1):
    for kind, num, name in re.findall(r'^> \*\*(\w+) 2\.(\d+) \((.*?)\)\.\*\*', open(os.path.join(WEEK, fn), encoding='utf8').read(), flags=re.M):
        items.append((int(num), kind, name, k))
c.true('FORMAL numbering is 2.1, 2.2, ... in reading order', [i[0] for i in items] == list(range(1, len(items) + 1)))
c.exact('FORMAL item count', len(items), 45)
ref = open(os.path.join(WEEK, 'reference.md'), encoding='utf8').read()
for num, kind, name, day in items:
    c.true('REF lists %s 2.%d (%s), Day %d' % (kind, num, name, day), ('**%s 2.%d (%s)**, Day %d' % (kind, num, name, day)) in ref)
# Day 1, Proposition 2.11 for worked example 3 and the chain on random vectors
z = np.array([-2.0, 0, 5, 0, -1, 4])
c.true('D1 Prop 2.11 chain on z', np.linalg.norm(z, np.inf) <= np.linalg.norm(z) <= np.linalg.norm(z, 1) <= np.sqrt(4) * np.linalg.norm(z) <= np.sqrt(6) * np.linalg.norm(z))
# Day 2, Proposition 2.18: A(d,-c) = A(-b,a) = 0 when ad = bc
a_, b_, c_, d_ = sp.symbols('a b c d')
A2 = M([[a_, b_], [c_, d_]])
c.exact('D2 Prop 2.18 A(d,-c)', A2 * M([d_, -c_]), M([a_ * d_ - b_ * c_, 0]))
c.exact('D2 Prop 2.18 A(-b,a)', A2 * M([-b_, a_]), M([0, a_ * d_ - b_ * c_]))
c.exact('D2 Prop 2.18 adjugate product', A2 * M([[d_, -b_], [-c_, a_]]), (a_ * d_ - b_ * c_) * sp.eye(2))
c.exact('D2 Prop 2.18 adjugate product, other order', M([[d_, -b_], [-c_, a_]]) * A2, (a_ * d_ - b_ * c_) * sp.eye(2))
# Day 3: Proposition 2.22 (E and its inverse), Theorem 2.23 on the example, Proposition 2.27 for 2x2
l_ = sp.symbols('l')
E21 = sp.eye(3); E21[1, 0] = -l_; E21i = sp.eye(3); E21i[1, 0] = l_
c.exact('D3 Prop 2.22 E^-1 E = I', E21i * E21, sp.eye(3)); c.exact('D3 Prop 2.22 E E^-1 = I', E21 * E21i, sp.eye(3))
c.exact('D3 Prop 2.27 pivots of a 2x2', sp.expand(a_ * (d_ - c_ / a_ * b_)), a_ * d_ - b_ * c_)
# Day 4: Proposition 2.34 (exact elimination count) and triangular solves
nn_ = sp.symbols('n', positive=True, integer=True); jj = sp.symbols('j', positive=True, integer=True)
c.exact('D4 Prop 2.34 closed form', sp.factor(sp.summation(jj * (2 * jj + 1), (jj, 1, nn_ - 1))), sp.factor((nn_ - 1) * nn_ * (4 * nn_ + 1) / 6))
c.exact('D4 Prop 2.34 n = 3', R(2 * 3 * 13, 6), 13); c.exact('D4 Prop 2.34 n = 3 by the sum', 1 * 3 + 2 * 5, 13)
c.exact('D4 Prop 2.34 leading term', sp.limit((nn_ - 1) * nn_ * (4 * nn_ + 1) / 6 / nn_ ** 3, nn_, sp.oo), R(2, 3))
c.exact('D4 Prop 2.34 sum of squares + sum', sp.simplify((nn_ - 1) * nn_ * (2 * nn_ - 1) / 3 + (nn_ - 1) * nn_ / 2 - (nn_ - 1) * nn_ * (4 * nn_ + 1) / 6), 0)
def back_sub_ops(n, unit):
    ops = 0
    for i in range(1, n + 1):
        ops += 2 * (i - 1) + (0 if unit else 1)
    return ops
c.true('D4 Prop 2.34 Ux=y costs n^2, Ly=b costs n^2-n', all(back_sub_ops(n, False) == n * n and back_sub_ops(n, True) == n * n - n for n in range(1, 40)))
c.exact('D4 Prop 2.29 example, 30x40 times 40x10 exact', 30 * 10 * (2 * 40 - 1), 23700)
# Day 5: Theorem 2.41 and Theorem 2.43 on Example 1; Corollary 2.44 shapes
A5 = M([[1, 3, 0, 2], [2, 6, 1, 7], [1, 3, 1, 5]])
c.exact('D5 Thm 2.41 dims', [A5.rank(), A5.T.rank(), len(A5.nullspace()), len(A5.T.nullspace())], [2, 2, 2, 1])
Bm = M([[1, -1, 1]]); c.exact('D5 Thm 2.43 proof: N(B) has dim r', len(Bm.nullspace()), 2)
c.true('D5 Thm 2.43 C(A) = N(B)', all((Bm * v)[0] == 0 for v in A5.columnspace()))
# reference sheet: determinants of the special maps, and the outer-product count 2n - 1 + m
th = sp.symbols('theta', real=True)
c.exact('REF det rotation', sp.simplify(M([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]]).det()), 1)
c.exact('REF det reflection', M([[1, 0], [0, -1]]).det(), -1); c.exact('REF det shear', M([[1, l_], [0, 1]]).det(), 1)
def outer_apply_ops(m, n):
    return (2 * n - 1) + m          # dot product v.x, then m scalings
c.exact('REF (uv^T)x count for m = n = 500', outer_apply_ops(500, 500), 2 * 500 - 1 + 500)
uu, vv = sp.symbols('u v'); c.exact('REF unit vectors |u-v|^2 = 2 - 2cos', 1 + 1 - 2 * sp.cos(th), 2 - 2 * sp.cos(th))
# ---- Lab: run every program and compare with the printed expected output
lab = open(os.path.join(WEEK, 'lab.md'), encoding='utf8').read()
codes = re.findall(r'```python\n(.*?)```', lab, flags=re.S)
outs = re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', lab, flags=re.S)
c.exact('LAB number of programs and outputs', [len(codes), len(outs)], [6, 6])
for k, (code, want) in enumerate(zip(codes, outs), 1):
    r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, timeout=60, cwd='/tmp')
    c.true('LAB %d runs without error or warning' % k, r.returncode == 0 and r.stderr == '')
    c.true('LAB %d output equals the expected output' % k, same_output(r.stdout, want)[0])
# independent recomputation of the lab numbers quoted in the prose
c.exact('LAB4 7x9 by 9x4: 28 entries of 17 operations', [7 * 4, 1 + 2 * 8, 28 * 17], [28, 17, 476])
def cost(m, n, p): return m * p * (2 * n - 1)
c.exact('LAB4 (AB)C and A(BC)', [cost(10, 100, 5) + cost(10, 5, 50), cost(100, 5, 50) + cost(10, 100, 50)], [14450, 144500])
c.exact('LAB4 ratio', R(144500, 14450), 10)
dims = [40, 200, 10, 300, 20, 5]
def all_costs(i, j):
    if i == j: return {0}
    out = set()
    for k in range(i, j):
        for x in all_costs(i, k):
            for y in all_costs(k + 1, j):
                out.add(x + y + cost(dims[i], dims[k + 1], dims[j + 1]))
    return out
ac = all_costs(0, 4)
c.exact('LAB4 cheapest and most expensive by brute force', [min(ac), max(ac)], [187250, 6415000])
c.exact('LAB4 left to right', cost(40, 200, 10) + cost(40, 10, 300) + cost(40, 300, 20) + cost(40, 20, 5), 874600)
c.close('LAB4 ratios 4.7 and 34', [round(874600 / 187250, 1), int(6415000 / 187250)], [4.7, 34])
c.exact('LAB4 cheapest grouping', cost(300, 20, 5) + cost(10, 300, 5) + cost(200, 10, 5) + cost(40, 200, 5), 187250)
rng5 = np.random.default_rng(5)
F5 = rng5.integers(-3, 4, size=(8, 3)); G5 = rng5.integers(-3, 4, size=(3, 6)); E5 = rng5.integers(-1, 2, size=(8, 6))
s5 = np.linalg.svd(F5 @ G5 + 1e-10 * E5, compute_uv=False)
c.close('LAB5 default tolerance about 5.5e-14', round(s5[0] * 8 * 2.0 ** -52 * 1e14, 1), 5.5)
c.true('LAB5 singular values 14 to 31 and about 1e-10', 14 < s5[2] < s5[0] < 31 and 1e-10 < s5[5] < s5[3] < 1e-9)
c.true('LAB5 tolerance 1e-8 separates the scales', np.sum(s5 > 1e-8) == 3 and np.sum(s5 > 1e-12) == 6)
c.true('LAB1 mean |cos| shrinks roughly like 1/sqrt(n)', 0.5 < (0.634 / 0.115) / np.sqrt(25) < 1.5 and 0.5 < (0.115 / 0.018) / np.sqrt(40) < 1.5)

c.done()
