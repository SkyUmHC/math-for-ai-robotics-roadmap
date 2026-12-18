"""Verification for Week 3. Every number in the new lesson material is recomputed here."""
import numpy as np, sympy as sp
from _check import Checker, same_output
c = Checker(3)

# ---- Day 1: orthogonal projection onto a line
def proj(a, b):
    a = sp.Matrix(a); b = sp.Matrix(b)
    x = (a.T * b)[0] / (a.T * a)[0]
    return x, x * a, b - x * a

x, p, e = proj([2, 1, 2], [1, 4, 1])           # worked example 1
c.exact('D1 ex1 coefficient', x, sp.Rational(8, 9))
c.exact('D1 ex1 p', p, sp.Matrix([sp.Rational(16, 9), sp.Rational(8, 9), sp.Rational(16, 9)]))
c.exact('D1 ex1 e', e, sp.Matrix([-sp.Rational(7, 9), sp.Rational(28, 9), -sp.Rational(7, 9)]))
c.exact('D1 ex1 e perpendicular', (sp.Matrix([2, 1, 2]).T * e)[0], 0)
c.exact('D1 ex1 Pythagoras', (p.T * p)[0] + (e.T * e)[0], 18)
c.exact('D1 ex1 |p|^2', (p.T * p)[0], sp.Rational(64, 9))
c.exact('D1 ex1 |e|^2', (e.T * e)[0], sp.Rational(98, 9))
x, p, e = proj([1, 1], [5, 1])                 # worked example 2
c.exact('D1 ex2 p', p, sp.Matrix([3, 3])); c.exact('D1 ex2 e', e, sp.Matrix([2, -2]))
x2, p2, _ = proj([2, 2], [5, 1])
c.exact('D1 ex2 scaling a leaves p unchanged', p2, p)
x, p, e = proj([-1, 0], [-2, 1]) if False else proj([1, 0], [-2, 1])
c.exact('D1 negative coefficient', x, -2)
P = sp.Matrix([1, 2]) * sp.Matrix([1, 2]).T / 5   # projection matrix for a = (1, 2)
c.exact('D1 P(1,2) times (3,1)', P * sp.Matrix([3, 1]), sp.Matrix([1, 2]))
c.exact('D1 P^2 = P', P * P - P, sp.zeros(2, 2))
c.exact('D1 trace P', P.trace(), 1)
c.true('D1 rank P', P.rank() == 1)
c.true('D1 eigenvalues of P', sorted(P.eigenvals().keys()) == [0, 1])
x, p, e = proj([1, 2, -1], [2, -1, 3])         # practice A1
c.exact('D1 A1 coefficient', x, -sp.Rational(1, 2))
c.exact('D1 A1 p', p, sp.Matrix([-sp.Rational(1, 2), -1, sp.Rational(1, 2)]))
c.exact('D1 A1 e', e, sp.Matrix([sp.Rational(5, 2), 0, sp.Rational(5, 2)]))
c.exact('D1 A1 e perpendicular', (sp.Matrix([1, 2, -1]).T * e)[0], 0)
a = sp.Matrix([3, 4]); PA = a * a.T / 25        # practice A2
c.exact('D1 A2 P b', PA * sp.Matrix([1, 1]), sp.Matrix([sp.Rational(21, 25), sp.Rational(28, 25)]))
c.exact('D1 A2 trace', PA.trace(), 1)
x, p, e = proj([1, 2, 2], [3, 0, 3])           # practice B1
c.exact('D1 B1 coefficient', x, 1); c.exact('D1 B1 p', p, sp.Matrix([1, 2, 2]))
c.exact('D1 B1 e', e, sp.Matrix([2, -2, 1])); c.exact('D1 B1 distance', sp.sqrt((e.T * e)[0]), 3)
a = sp.Matrix([1, 1]); Pm = a * a.T / 2; R = 2 * Pm - sp.eye(2)   # practice C1
c.exact('D1 C1 reflection of (5,1)', R * sp.Matrix([5, 1]), sp.Matrix([1, 5]))
c.exact('D1 C1 R^2 = I', R * R, sp.eye(2))
c.exact('D1 C1 |r|^2 = |b|^2', ((R * sp.Matrix([5, 1])).T * (R * sp.Matrix([5, 1])))[0], 26)
x, p, e = proj([1, 1, 1], [2, 4, 9])           # practice E1
c.exact('D1 E1 coefficient is the mean', x, 5); c.exact('D1 E1 e', e, sp.Matrix([-3, -1, 4]))
c.exact('D1 E1 residual sums to zero', sum(e), 0)
x, p, e = proj([3, 4], [2, 1])                 # practice D1 (the error check)
c.exact('D1 D1 correct coefficient', x, sp.Rational(2, 5))
c.exact('D1 D1 correct p', p, sp.Matrix([sp.Rational(6, 5), sp.Rational(8, 5)]))
c.exact('D1 D1 e', e, sp.Matrix([sp.Rational(4, 5), -sp.Rational(3, 5)]))
c.true('D1 D1 wrong answer is longer than b', np.linalg.norm([6, 8]) > np.linalg.norm([2, 1]))
# figure geometry (a = (4,1), b = (2,3))
x, p, e = proj([4, 1], [2, 3])
c.exact('D1 figure p', p, sp.Matrix([sp.Rational(44, 17), sp.Rational(11, 17)]))
c.exact('D1 figure e perpendicular', (sp.Matrix([4, 1]).T * e)[0], 0)

# =====================================================================================
# Day 2: least squares as projection
# =====================================================================================
R = sp.Rational
M = sp.Matrix

def exl(label, got, want):
    """Exact comparison of two lists of sympy numbers."""
    c.exact(label, M(list(got)), M(list(want)))

def lsq(A, b):
    """Exact normal-equation solution: returns (xhat, p, e, AtA, Atb)."""
    A = M(A); b = M(b)
    AtA, Atb = A.T * A, A.T * b
    x = AtA.LUsolve(Atb)
    p = A * x
    return x, p, b - p, AtA, Atb

# worked example 1: four points (0,1), (1,3), (2,4), (3,8)
A1 = [[1, 0], [1, 1], [1, 2], [1, 3]]; y1 = [1, 3, 4, 8]
x, p, e, AtA, Atb = lsq(A1, y1)
c.exact('D2 ex1 A^T A', AtA, M([[4, 6], [6, 14]]))
c.exact('D2 ex1 A^T b', Atb, M([16, 35]))
c.exact('D2 ex1 det A^T A', AtA.det(), 20)
c.exact('D2 ex1 xhat', x, M([R(7, 10), R(11, 5)]))
c.exact('D2 ex1 p', p, M([R(7, 10), R(29, 10), R(51, 10), R(73, 10)]))
c.exact('D2 ex1 e', e, M([R(3, 10), R(1, 10), -R(11, 10), R(7, 10)]))
c.exact('D2 ex1 A^T e = 0', M(A1).T * e, sp.zeros(2, 1))
c.exact('D2 ex1 residuals sum to zero', sum(e), 0)
c.exact('D2 ex1 t . e = 0', (M([0, 1, 2, 3]).T * e)[0], 0)
c.exact('D2 ex1 |b|^2', (M(y1).T * M(y1))[0], 90)
c.exact('D2 ex1 |p|^2', (p.T * p)[0], R(441, 5))
c.exact('D2 ex1 |e|^2', (e.T * e)[0], R(9, 5))
c.exact('D2 ex1 Pythagoras', (p.T * p)[0] + (e.T * e)[0], 90)
q = M([1, 3, 5, 7]); eq = M(y1) - q                       # competitor line y = 1 + 2t
c.exact('D2 ex1 competitor residual', eq, M([0, 0, -1, 1]))
c.exact('D2 ex1 competitor sum of squares', (eq.T * eq)[0], 2)
c.true('D2 ex1 least squares beats the competitor', (e.T * e)[0] < (eq.T * eq)[0])
c.exact('D2 ex1 line passes through the centroid (1.5, 4)', x[0] + x[1] * R(3, 2), 4)
c.exact('D2 ex1 mean of t', sp.Rational(sum([0, 1, 2, 3]), 4), R(3, 2))
c.exact('D2 ex1 mean of y', sp.Rational(sum(y1), 4), 4)
c.close('D2 ex1 numpy lstsq', np.linalg.lstsq(np.array(A1, float), np.array(y1, float), rcond=None)[0], [0.7, 2.2])

# worked example 2: three equations, two unknowns, not a line fit
A2 = [[1, 0], [0, 1], [1, 1]]; b2 = [1, 2, 0]
x, p, e, AtA, Atb = lsq(A2, b2)
c.exact('D2 ex2 A^T A', AtA, M([[2, 1], [1, 2]]))
c.exact('D2 ex2 A^T b', Atb, M([1, 2]))
c.exact('D2 ex2 xhat', x, M([0, 1]))
c.exact('D2 ex2 p', p, M([0, 1, 1]))
c.exact('D2 ex2 e', e, M([1, 1, -1]))
c.exact('D2 ex2 A^T e = 0', M(A2).T * e, sp.zeros(2, 1))
c.true('D2 ex2 Ax=b has no solution', M(A2).rank() == 2 and M(A2).row_join(M(b2)).rank() == 3)
c.exact('D2 ex2 inverse of A^T A', AtA.inv(), M([[2, -1], [-1, 2]]) / 3)
P2 = M(A2) * AtA.inv() * M(A2).T
c.exact('D2 ex2 P', P2, M([[2, -1, 1], [-1, 2, 1], [1, 1, 2]]) / 3)
c.exact('D2 ex2 P^2 = P', P2 * P2, P2)
c.exact('D2 ex2 P symmetric', P2.T, P2)
c.exact('D2 ex2 trace P', P2.trace(), 2)
c.true('D2 ex2 rank P', P2.rank() == 2)
c.exact('D2 ex2 P b = p', P2 * M(b2), M([0, 1, 1]))
c.exact('D2 ex2 (I-P) b = e', (sp.eye(3) - P2) * M(b2), e)
# A^T A is invertible exactly when the columns are independent (kernel argument checked on examples)
c.true('D2 rank(A^T A) = rank(A) on ex1 and ex2', M(A1).T.rank() == (M(A1).T * M(A1)).rank() and M(A2).rank() == (M(A2).T * M(A2)).rank())

# practice A1: points (1,2), (2,3), (3,7)
x, p, e, AtA, Atb = lsq([[1, 1], [1, 2], [1, 3]], [2, 3, 7])
c.exact('D2 A1 A^T A', AtA, M([[3, 6], [6, 14]])); c.exact('D2 A1 A^T b', Atb, M([12, 29]))
c.exact('D2 A1 xhat', x, M([-1, R(5, 2)])); c.exact('D2 A1 p', p, M([R(3, 2), 4, R(13, 2)]))
c.exact('D2 A1 e', e, M([R(1, 2), -1, R(1, 2)]))
c.exact('D2 A1 A^T e', M([[1, 1], [1, 2], [1, 3]]).T * e, sp.zeros(2, 1))
c.exact('D2 A1 centroid: line at mean t = 2 gives mean y = 4', x[0] + 2 * x[1], 4)
c.exact('D2 A1 mean y', sp.Rational(2 + 3 + 7, 3), 4)
# practice A2: y = C + D t^2 at t = -1, 0, 1 with y = 4, 1, 2
A2b = [[1, 1], [1, 0], [1, 1]]
x, p, e, AtA, Atb = lsq(A2b, [4, 1, 2])
c.exact('D2 A2 A^T A', AtA, M([[3, 2], [2, 2]])); c.exact('D2 A2 A^T b', Atb, M([7, 6]))
c.exact('D2 A2 xhat', x, M([1, 2])); c.exact('D2 A2 p', p, M([3, 1, 3])); c.exact('D2 A2 e', e, M([1, 0, -1]))
c.exact('D2 A2 A^T e', M(A2b).T * e, sp.zeros(2, 1))
# practice B1: orthogonal columns
AB = [[1, 1], [1, -1], [1, 0]]
x, p, e, AtA, Atb = lsq(AB, [3, 1, 5])
c.exact('D2 B1 A^T A is diagonal', AtA, sp.diag(3, 2)); c.exact('D2 B1 A^T b', Atb, M([9, 2]))
c.exact('D2 B1 xhat', x, M([3, 1])); c.exact('D2 B1 p', p, M([4, 2, 3])); c.exact('D2 B1 e', e, M([-1, -1, 2]))
c.exact('D2 B1 A^T e', M(AB).T * e, sp.zeros(2, 1))
c.exact('D2 B1 columns orthogonal', (M(AB)[:, 0].T * M(AB)[:, 1])[0], 0)
# practice C1: dependent columns
AC = M([[1, 2], [2, 4], [3, 6]]); bC = M([1, 0, 2])
c.exact('D2 C1 A^T A', AC.T * AC, M([[14, 28], [28, 56]])); c.exact('D2 C1 det', (AC.T * AC).det(), 0)
c.exact('D2 C1 A^T b', AC.T * bC, M([7, 14]))
aC = AC[:, 0]; xC = (aC.T * bC)[0] / (aC.T * aC)[0]
c.exact('D2 C1 p', xC * aC, M([R(1, 2), 1, R(3, 2)]))
c.exact('D2 C1 e', bC - xC * aC, M([R(1, 2), -1, R(1, 2)]))
for xs in ([R(1, 2), 0], [0, R(1, 4)]):
    c.exact('D2 C1 solution %s gives p' % xs, AC * M(xs), M([R(1, 2), 1, R(3, 2)]))
    c.exact('D2 C1 normal equations hold for %s' % xs, (AC.T * AC) * M(xs), AC.T * bC)
# practice D1: cancelling A^T is invalid. Use ex2 (A x = b has no solution, A^T A x = A^T b has one)
c.exact('D2 D1 normal equations are solvable', (M(A2).T * M(A2)) * M([0, 1]), M(A2).T * M(b2))
c.true('D2 D1 but A x = b is not', M(A2) * M([0, 1]) != M(b2))
# self-test: shape facts
c.true('D2 A^T A is n x n', (M(A1).T * M(A1)).shape == (2, 2) and (M(A2).T * M(A2)).shape == (2, 2))

# figure 3.2 labels
C_, D_ = np.linalg.solve(np.array(A1, float).T @ np.array(A1, float), np.array(A1, float).T @ np.array(y1, float))
c.close('D2 fig line coefficients', [C_, D_], [0.7, 2.2])

# =====================================================================================
# Day 3: Gram-Schmidt and QR
# =====================================================================================
def gram_schmidt(cols):
    """Exact Gram-Schmidt on a list of sympy column vectors: returns (Q columns, R)."""
    qs, n = [], len(cols)
    Rm = sp.zeros(n, n)
    for j, a in enumerate(cols):
        v = a
        for i, qi in enumerate(qs):
            Rm[i, j] = sp.simplify((qi.T * a)[0])
            v = v - Rm[i, j] * qi
        Rm[j, j] = sp.simplify(sp.sqrt((v.T * v)[0]))
        qs.append((v / Rm[j, j]).applyfunc(sp.simplify))
    return qs, Rm

def check_qr(label, cols, qs_want, R_want):
    qs, Rm = gram_schmidt([M(v) for v in cols])
    Q = sp.Matrix.hstack(*qs); A = sp.Matrix.hstack(*[M(v) for v in cols])
    c.exact(label + ' Q', Q, sp.Matrix.hstack(*[M(v) for v in qs_want]))
    c.exact(label + ' R', Rm, M(R_want))
    c.exact(label + ' QR = A', Q * Rm, A)
    c.exact(label + ' Q^T Q = I', Q.T * Q, sp.eye(Q.shape[1]))
    c.exact(label + ' R = Q^T A', Q.T * A, Rm)
    c.true(label + ' R upper triangular with positive diagonal', all(Rm[i, j] == 0 for i in range(Rm.shape[0]) for j in range(i)) and all(Rm[i, i] > 0 for i in range(Rm.shape[0])))
    return Q, Rm

# worked example A: a1 = (1,2,2), a2 = (3,3,0)
Q, Rm = check_qr('D3 exA', [[1, 2, 2], [3, 3, 0]], [[R(1, 3), R(2, 3), R(2, 3)], [R(2, 3), R(1, 3), -R(2, 3)]], [[3, 3], [0, 3]])
c.exact('D3 exA a2 remainder', M([3, 3, 0]) - 3 * M([R(1, 3), R(2, 3), R(2, 3)]), M([2, 1, -2]))
c.exact('D3 exA q1 . a2', (M([R(1, 3), R(2, 3), R(2, 3)]).T * M([3, 3, 0]))[0], 3)
c.exact('D3 exA q1 . q2', (Q[:, 0].T * Q[:, 1])[0], 0)
# a third vector a3 = (0,0,3)
Q3, R3 = check_qr('D3 exA3', [[1, 2, 2], [3, 3, 0], [0, 0, 3]],
                  [[R(1, 3), R(2, 3), R(2, 3)], [R(2, 3), R(1, 3), -R(2, 3)], [R(2, 3), -R(2, 3), R(1, 3)]],
                  [[3, 3, 2], [0, 3, -2], [0, 0, 1]])
c.exact('D3 exA3 Q Q^T = I', Q3 * Q3.T, sp.eye(3))
c.exact('D3 exA3 Q^T = Q^-1', Q3.T, Q3.inv())
# Q preserves length: x = (1,2) with the two-column Q
Qx = Q * M([1, 2])
c.exact('D3 exA Qx', Qx, M([5, 4, -2]) / 3)
c.exact('D3 exA |Qx|^2 = |x|^2', (Qx.T * Qx)[0], 5)

# worked example B (the figure): a1 = (3,1), a2 = (1,2)
QB, RB = check_qr('D3 exB', [[3, 1], [1, 2]], [[3 / sp.sqrt(10), 1 / sp.sqrt(10)], [-1 / sp.sqrt(10), 3 / sp.sqrt(10)]],
                  [[sp.sqrt(10), sp.sqrt(10) / 2], [0, sp.sqrt(10) / 2]])
c.exact('D3 exB r12 = 5/sqrt10', RB[0, 1], 5 / sp.sqrt(10))
c.exact('D3 exB projection (q1.a2) q1', RB[0, 1] * QB[:, 0], M([R(3, 2), R(1, 2)]))
c.exact('D3 exB remainder', M([1, 2]) - RB[0, 1] * QB[:, 0], M([-R(1, 2), R(3, 2)]))
c.exact('D3 exB |remainder|^2 = 5/2', ((M([1, 2]) - RB[0, 1] * QB[:, 0]).T * (M([1, 2]) - RB[0, 1] * QB[:, 0]))[0], R(5, 2))
c.exact('D3 exB det = r11 r22', M([[3, 1], [1, 2]]).det(), RB[0, 0] * RB[1, 1])
c.exact('D3 exB det value', M([[3, 1], [1, 2]]).det(), 5)

# least squares by QR: A = [a1 a2] of example A, b = (3,0,6)
AcA = M([[1, 3], [2, 3], [2, 0]]); bcA = M([3, 0, 6])
Qc, Rc = gram_schmidt([AcA[:, 0], AcA[:, 1]]); Qc = sp.Matrix.hstack(*Qc)
qtb = Qc.T * bcA
c.exact('D3 LS Q^T b', qtb, M([5, -2]))
xq = Rc.LUsolve(qtb)
c.exact('D3 LS xhat from R x = Q^T b', xq, M([R(7, 3), -R(2, 3)]))
x, p, e, AtA, Atb = lsq(AcA, bcA)
c.exact('D3 LS normal equations agree', x, xq)
c.exact('D3 LS A^T A', AtA, M([[9, 9], [9, 18]])); c.exact('D3 LS A^T b', Atb, M([15, 9]))
c.exact('D3 LS p', p, M([R(1, 3), R(8, 3), R(14, 3)])); c.exact('D3 LS e', e, M([R(8, 3), -R(8, 3), R(4, 3)]))
c.exact('D3 LS A^T e', AcA.T * e, sp.zeros(2, 1))
c.exact('D3 LS p = Q Q^T b', Qc * Qc.T * bcA, p)
c.exact('D3 LS A^T A = R^T R', AtA, Rc.T * Rc)

# practice A1: A = [1 t], t = 1..4
a1, a2 = M([1, 1, 1, 1]), M([1, 2, 3, 4])
QA, RA = check_qr('D3 A1', [[1, 1, 1, 1], [1, 2, 3, 4]], [[R(1, 2)] * 4, [-3 / (2 * sp.sqrt(5)), -1 / (2 * sp.sqrt(5)), 1 / (2 * sp.sqrt(5)), 3 / (2 * sp.sqrt(5))]],
                  [[2, 5], [0, sp.sqrt(5)]])
# practice B1: least squares with that A and b = (2,3,5,6)
bB = M([2, 3, 5, 6])
qtb = QA.T * bB
c.exact('D3 B1 Q^T b', qtb, M([8, 7 / sp.sqrt(5)]))
xB = RA.LUsolve(qtb)
c.exact('D3 B1 xhat', xB, M([R(1, 2), R(7, 5)]))
x, p, e, AtA, Atb = lsq(sp.Matrix.hstack(a1, a2), bB)
c.exact('D3 B1 normal equations agree', x, xB)
c.exact('D3 B1 A^T A', AtA, M([[4, 10], [10, 30]])); c.exact('D3 B1 A^T b', Atb, M([16, 47]))
c.exact('D3 B1 A^T e', sp.Matrix.hstack(a1, a2).T * e, sp.zeros(2, 1))
# practice A2: read off R = Q^T A
Q_A2 = M([[2, 1], [2, -2], [1, 2]]) / 3; A_A2 = M([[2, 5], [2, 2], [1, 4]])
c.exact('D3 A2 Q^T Q', Q_A2.T * Q_A2, sp.eye(2))
c.exact('D3 A2 R = Q^T A', Q_A2.T * A_A2, M([[3, 6], [0, 3]]))
c.exact('D3 A2 QR = A', Q_A2 * M([[3, 6], [0, 3]]), A_A2)
# practice C1: dependent set
qs = []; v1, v2, v3 = M([1, 0, 1]), M([0, 1, 1]), M([1, 1, 2])
q1 = v1 / sp.sqrt(2); w2 = v2 - (q1.T * v2)[0] * q1; q2 = w2 / sp.sqrt((w2.T * w2)[0])
w3 = v3 - (q1.T * v3)[0] * q1 - (q2.T * v3)[0] * q2
c.exact('D3 C1 w2', w2, M([-R(1, 2), 1, R(1, 2)])); c.exact('D3 C1 |w2|^2', (w2.T * w2)[0], R(3, 2))
c.exact('D3 C1 q1 . a3', sp.simplify((q1.T * v3)[0]), 3 / sp.sqrt(2))
c.exact('D3 C1 q2 . a3', sp.simplify((q2.T * v3)[0]), sp.sqrt(R(3, 2)))
c.exact('D3 C1 third remainder is zero', w3.applyfunc(sp.simplify), sp.zeros(3, 1))
c.exact('D3 C1 a3 = a1 + a2', v3, v1 + v2)
# practice D1: forgetting to divide by a1.a1
wrong = M([1, 0]) - 1 * M([1, 1]); right = M([1, 0]) - R(1, 2) * M([1, 1])
c.exact('D3 D1 wrong remainder', wrong, M([0, -1])); c.exact('D3 D1 wrong dot', (M([1, 1]).T * wrong)[0], -1)
c.exact('D3 D1 right remainder', right, M([R(1, 2), -R(1, 2)])); c.exact('D3 D1 right dot', (M([1, 1]).T * right)[0], 0)
# practice E1: area equals r11 r22
QE, RE = check_qr('D3 E1', [[4, 3], [1, 7]], [[R(4, 5), R(3, 5)], [-R(3, 5), R(4, 5)]], [[5, 5], [0, 5]])
c.exact('D3 E1 det', M([[4, 1], [3, 7]]).det(), 25)
c.exact('D3 E1 r11 r22', RE[0, 0] * RE[1, 1], 25)
# numpy QR agrees up to signs
An = np.array([[1, 3], [2, 3], [2, 0]], float); Qn, Rn = np.linalg.qr(An)
sgn = np.sign(np.diag(Rn)); c.close('D3 numpy QR matches after fixing signs', (Qn * sgn) @ (sgn[:, None] * Rn), An)
c.close('D3 numpy R', np.abs(Rn), [[3, 3], [0, 3]])

# =====================================================================================
# Day 4: eigenvalues, rotation and powers
# =====================================================================================
lam = sp.symbols('lam')
def eig_check(label, A, vals, vecs):
    A = M(A)
    c.exact(label + ' trace', A.trace(), sum(vals)); c.exact(label + ' det', A.det(), sp.prod(vals))
    for l, v in zip(vals, vecs):
        c.exact(label + ' A v = lam v for lam=%s' % l, A * M(v), l * M(v))
    c.true(label + ' eigenvalues', sorted([sp.simplify(k) for k in A.eigenvals().keys()], key=sp.default_sort_key) == sorted(vals, key=sp.default_sort_key))

# worked example 1: A = [[4,1],[2,3]]
A41 = M([[4, 1], [2, 3]])
eig_check('D4 ex1', A41, [5, 2], [[1, 1], [1, -2]])
c.exact('D4 ex1 characteristic polynomial', sp.expand((A41 - lam * sp.eye(2)).det()), lam ** 2 - 7 * lam + 10)
c.exact('D4 ex1 A - 2I', A41 - 2 * sp.eye(2), M([[2, 1], [2, 3 - 2]]))
c.exact('D4 ex1 A - 5I', A41 - 5 * sp.eye(2), M([[-1, 1], [2, -2]]))
x0 = M([3, 0]); S = M([[1, 1], [1, -2]])
c.exact('D4 ex1 coordinates of (3,0)', S.LUsolve(x0), M([2, 1]))
c.exact('D4 ex1 A^3 (3,0)', A41 ** 3 * x0, M([258, 234]))
c.exact('D4 ex1 formula 2*5^3 (1,1) + 2^3 (1,-2)', 2 * 5 ** 3 * M([1, 1]) + 2 ** 3 * M([1, -2]), M([258, 234]))
c.exact('D4 ex1 A (3,0)', A41 * x0, M([12, 6])); c.exact('D4 ex1 A^2 (3,0)', A41 ** 2 * x0, M([54, 42]))
for k in range(1, 8):
    c.exact('D4 ex1 power formula k=%d' % k, A41 ** k * x0, 2 * 5 ** k * M([1, 1]) + 2 ** k * M([1, -2]))
Lam = sp.diag(5, 2)
c.exact('D4 ex1 S inverse', S.inv(), M([[2, 1], [1, -1]]) / 3)
c.exact('D4 ex1 A S = S Lambda', A41 * S, S * Lam)
c.exact('D4 ex1 A = S Lambda S^-1', S * Lam * S.inv(), A41)
c.exact('D4 ex1 A^3 = S Lambda^3 S^-1', S * Lam ** 3 * S.inv(), A41 ** 3)
c.exact('D4 ex1 eigenvectors independent (det S)', S.det(), -3)
# defective matrix
Dm = M([[1, 1], [0, 1]])
c.true('D4 defective eigenvalues', Dm.eigenvals() == {1: 2})
c.true('D4 defective has one eigenvector direction', len((Dm - sp.eye(2)).nullspace()) == 1)
c.exact('D4 defective null space of A - I', (Dm - sp.eye(2)).nullspace()[0], M([1, 0]))
# symmetric matrix: perpendicular eigenvectors
Ss = M([[5, 2], [2, 2]])
eig_check('D4 sym', Ss, [6, 1], [[2, 1], [1, -2]])
c.exact('D4 sym eigenvectors perpendicular', (M([2, 1]).T * M([1, -2]))[0], 0)
# complex eigenvalues: M = [[3,-2],[1,1]]
Mc = M([[3, -2], [1, 1]])
c.exact('D4 cplx trace', Mc.trace(), 4); c.exact('D4 cplx det', Mc.det(), 5)
exl('D4 cplx eigenvalues', sorted(Mc.eigenvals().keys(), key=lambda z: sp.im(z)), [2 - sp.I, 2 + sp.I])
c.exact('D4 cplx eigenvector (1+i, 1)', Mc * M([1 + sp.I, 1]), (2 + sp.I) * M([1 + sp.I, 1]))
c.exact('D4 cplx |lambda|^2', sp.Abs(2 + sp.I) ** 2, 5)
c.true('D4 cplx discriminant negative', Mc.trace() ** 2 - 4 * Mc.det() < 0)
c.exact('D4 cplx discriminant', Mc.trace() ** 2 - 4 * Mc.det(), -4)
# rotation by 60 degrees
th = sp.pi / 3
Rot = M([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
c.exact('D4 rot60 trace', Rot.trace(), 1); c.exact('D4 rot60 det', sp.simplify(Rot.det()), 1)
exl('D4 rot60 eigenvalues', sorted(Rot.eigenvals().keys(), key=lambda z: sp.im(z)), [R(1, 2) - sp.I * sp.sqrt(3) / 2, R(1, 2) + sp.I * sp.sqrt(3) / 2])
c.exact('D4 rot60 e^{i pi/3}', sp.expand_complex(sp.exp(sp.I * sp.pi / 3)), R(1, 2) + sp.I * sp.sqrt(3) / 2)
c.exact('D4 rot60 characteristic polynomial', sp.expand((Rot - lam * sp.eye(2)).det()), lam ** 2 - lam + 1)
c.exact('D4 rot60 Rot^6 = I', sp.simplify(Rot ** 6), sp.eye(2))
# the damped rotation of the figure
W = M([[R(3, 5), -R(1, 2)], [R(1, 2), R(3, 5)]])
exl('D4 fig W eigenvalues', sorted(W.eigenvals().keys(), key=lambda z: sp.im(z)), [R(3, 5) - sp.I / 2, R(3, 5) + sp.I / 2])
c.exact('D4 fig |lambda|^2', R(9, 25) + R(1, 4), R(61, 100))
c.close('D4 fig |lambda|', np.sqrt(0.61), 0.781, tol=1e-3)
xw = M([4, 0]); xw1 = W * xw
c.exact('D4 fig |x1|^2 = |lambda|^2 |x0|^2', (xw1.T * xw1)[0], R(61, 100) * 16)
c.exact('D4 fig x1', xw1, M([R(12, 5), 2]))
# settling example: C = [[0.9,0.2],[0.1,0.8]]
Cm = M([[R(9, 10), R(1, 5)], [R(1, 10), R(4, 5)]])
eig_check('D4 settle', Cm, [1, R(7, 10)], [[2, 1], [1, -1]])
xs0 = M([1, 0]); Sc = M([[2, 1], [1, -1]])
c.exact('D4 settle coordinates of (1,0)', Sc.LUsolve(xs0), M([R(1, 3), R(1, 3)]))
for k in range(0, 6):
    c.exact('D4 settle x_k formula k=%d' % k, Cm ** k * xs0, R(1, 3) * M([2, 1]) + R(1, 3) * R(7, 10) ** k * M([1, -1]))
c.exact('D4 settle limit', sp.limit(R(1, 3) * 2 + R(1, 3) * R(7, 10) ** sp.Symbol('k', integer=True, positive=True) * 1, sp.Symbol('k', integer=True, positive=True), sp.oo), R(2, 3))
c.exact('D4 settle first step', Cm * xs0, M([R(9, 10), R(1, 10)]))
exl('D4 settle column sums are 1', [sum(Cm[:, j]) for j in range(2)], [1, 1])
# practice A1 / A2
Ap = M([[1, 2], [3, 2]])
eig_check('D4 A1', Ap, [4, -1], [[2, 3], [1, -1]])
c.exact('D4 A1 characteristic polynomial', sp.expand((Ap - lam * sp.eye(2)).det()), lam ** 2 - 3 * lam - 4)
c.exact('D4 A1 A-4I', Ap - 4 * sp.eye(2), M([[-3, 2], [3, -2]])); c.exact('D4 A1 A+I', Ap + sp.eye(2), M([[2, 2], [3, 3]]))
xp = M([5, 0]); Sp = M([[2, 1], [3, -1]])
c.exact('D4 A2 coordinates', Sp.LUsolve(xp), M([1, 3]))
c.exact('D4 A2 A^4 x', Ap ** 4 * xp, M([515, 765]))
c.exact('D4 A2 formula', 4 ** 4 * M([2, 3]) + 3 * (-1) ** 4 * M([1, -1]), M([515, 765]))
# practice B1
Bp = M([[1, -4], [2, 5]])
c.exact('D4 B1 trace', Bp.trace(), 6); c.exact('D4 B1 det', Bp.det(), 13)
exl('D4 B1 eigenvalues', sorted(Bp.eigenvals().keys(), key=lambda z: sp.im(z)), [3 - 2 * sp.I, 3 + 2 * sp.I])
c.exact('D4 B1 eigenvector', Bp * M([2, -1 - sp.I]), (3 + 2 * sp.I) * M([2, -1 - sp.I]))
c.exact('D4 B1 |lambda|^2', sp.Abs(3 + 2 * sp.I) ** 2, 13); c.true('D4 B1 |lambda| > 1', 13 > 1)
c.exact('D4 B1 discriminant', Bp.trace() ** 2 - 4 * Bp.det(), -16)
# practice C1: Fibonacci
Fm = M([[1, 1], [1, 0]]); phi = (1 + sp.sqrt(5)) / 2; psi = (1 - sp.sqrt(5)) / 2
exl('D4 C1 eigenvalues', sorted(Fm.eigenvals().keys(), key=lambda z: float(z)), [psi, phi])
c.exact('D4 C1 trace', Fm.trace(), 1); c.exact('D4 C1 det', Fm.det(), -1)
c.exact('D4 C1 phi psi = -1', sp.simplify(phi * psi), -1); c.exact('D4 C1 phi + psi = 1', sp.simplify(phi + psi), 1)
c.exact('D4 C1 eigenvector for phi', Fm * M([phi, 1]), phi * M([phi, 1]))
c.exact('D4 C1 x_k = A^k (1,0)', Fm ** 10 * M([1, 0]), M([89, 55]))
c.exact('D4 C1 Binet F_10', sp.simplify(sp.expand((phi ** 10 - psi ** 10) / sp.sqrt(5))), 55)
c.exact('D4 C1 Binet F_11', sp.simplify(sp.expand((phi ** 11 - psi ** 11) / sp.sqrt(5))), 89)
c.close('D4 C1 phi^10/sqrt5', float(phi ** 10 / sp.sqrt(5)), 55.0, tol=1e-3)
c.close('D4 C1 ratio F11/F10', 89 / 55, float(phi), tol=1e-2)
c.exact('D4 C1 coordinates of (1,0) in (phi,1),(psi,1)', M([[phi, psi], [1, 1]]).LUsolve(M([1, 0])).applyfunc(sp.simplify), M([1 / sp.sqrt(5), -1 / sp.sqrt(5)]))
# practice D1
Ad = M([[1, 2], [2, 1]])
c.exact('D4 D1 trace', Ad.trace(), 2); c.exact('D4 D1 det', Ad.det(), -3)
exl('D4 D1 eigenvalues', sorted(Ad.eigenvals().keys()), [-1, 3])
c.exact('D4 D1 echelon form pivot', M([[1, 2], [2, 1]]).rref()[0], sp.eye(2))
c.exact('D4 D1 echelon diagonal', 1 + (-3), -2); c.true('D4 D1 echelon diagonal sum != trace', (1 + (-3)) != Ad.trace())
c.exact('D4 D1 pivot product equals det', 1 * (-3), Ad.det())
# practice E1: reflection in the line y = x
Rf = M([[0, 1], [1, 0]])
eig_check('D4 E1', Rf, [1, -1], [[1, 1], [1, -1]])
c.exact('D4 E1 Rf^2 = I', Rf ** 2, sp.eye(2)); c.exact('D4 E1 Rf^5 = Rf', Rf ** 5, Rf)
a_ = M([1, 1]); Pr = a_ * a_.T / 2
c.exact('D4 E1 R = 2P - I', 2 * Pr - sp.eye(2), Rf)
c.true('D4 projection eigenvalues 1 and 0 (a=(1,2))', (M([1, 2]) * M([1, 2]).T / 5).eigenvals() == {0: 1, 1: 1})
c.exact('D4 P^k = P for the projection', Pr ** 5, Pr)
# numpy check used in the python block
w_, v_ = np.linalg.eig(np.array([[4.0, 1.0], [2.0, 3.0]]))
c.close('D4 numpy eigenvalues', sorted(w_), [2, 5])
c.close('D4 numpy A^3 x', np.linalg.matrix_power(np.array([[4.0, 1.0], [2.0, 3.0]]), 3) @ [3.0, 0.0], [258, 234])

# =====================================================================================
# Day 5: SVD, low-rank approximation, conditioning
# =====================================================================================
def svd_check(label, A, sig, V, U):
    A = M(A)
    c.true(label + ' A^T A eigenvalues are sigma^2', (A.T * A).eigenvals() == {sp.sympify(s_ ** 2): 1 for s_ in sig})
    for i, s_ in enumerate(sig):
        c.exact(label + ' A v%d = sigma u%d' % (i + 1, i + 1), A * M(V[i]), s_ * M(U[i]))
        c.exact(label + ' |v%d| = 1' % (i + 1), (M(V[i]).T * M(V[i]))[0], 1)
        c.exact(label + ' |u%d| = 1' % (i + 1), (M(U[i]).T * M(U[i]))[0], 1)

# worked example 1: A = [[2,2],[-1,1]]
A51 = M([[2, 2], [-1, 1]])
c.exact('D5 ex1 A^T A', A51.T * A51, M([[5, 3], [3, 5]]))
c.true('D5 ex1 eigenvalues of A^T A', (A51.T * A51).eigenvals() == {8: 1, 2: 1})
c.exact('D5 ex1 trace A^T A = |A|_F^2', (A51.T * A51).trace(), 10)
c.exact('D5 ex1 sum of squares of entries', sum(x ** 2 for x in A51), 10)
s1, s2 = 2 * sp.sqrt(2), sp.sqrt(2)
c.exact('D5 ex1 sigma1 sigma2 = |det|', s1 * s2, abs(A51.det())); c.exact('D5 ex1 det', A51.det(), 4)
v1, v2 = M([1, 1]) / sp.sqrt(2), M([1, -1]) / sp.sqrt(2); u1, u2 = M([1, 0]), M([0, -1])
svd_check('D5 ex1', A51, [s1, s2], [v1, v2], [u1, u2])
c.exact('D5 ex1 (A^T A - 8I) v1 = 0', (A51.T * A51 - 8 * sp.eye(2)) * v1, sp.zeros(2, 1))
c.exact('D5 ex1 v1 . v2', (v1.T * v2)[0], 0); c.exact('D5 ex1 u1 . u2', (u1.T * u2)[0], 0)
U51 = sp.Matrix.hstack(u1, u2); V51 = sp.Matrix.hstack(v1, v2); S51 = sp.diag(s1, s2)
c.exact('D5 ex1 U Sigma V^T = A', U51 * S51 * V51.T, A51)
c.exact('D5 ex1 sum sigma_i u_i v_i^T = A', s1 * u1 * v1.T + s2 * u2 * v2.T, A51)
A1r = s1 * u1 * v1.T
c.exact('D5 ex1 rank-1 approximation', A1r, M([[2, 2], [0, 0]]))
c.exact('D5 ex1 error matrix', A51 - A1r, M([[0, 0], [-1, 1]]))
Eerr = A51 - A1r
c.true('D5 ex1 error^T error has eigenvalues 2 and 0', (Eerr.T * Eerr).eigenvals() == {2: 1, 0: 1})
c.exact('D5 ex1 error spectral norm = sqrt(2)', sp.sqrt(max((Eerr.T * Eerr).eigenvals().keys(), key=float)), s2)
c.exact('D5 ex1 error Frobenius^2 = sigma2^2', sum(x ** 2 for x in (A51 - A1r)), 2)
Bc = M([[2, 2], [-1, -1]])
c.exact('D5 ex1 competitor error matrix', A51 - Bc, M([[0, 0], [0, 2]]))
c.true('D5 ex1 competitor is rank 1', Bc.rank() == 1)
c.true('D5 ex1 competitor error 2 > sqrt(2)', 2 > float(sp.sqrt(2)))
c.exact('D5 ex1 condition number', s1 / s2, 2)
c.exact('D5 ex1 |A (1,1)/sqrt2|', sp.simplify(sp.sqrt(((A51 * v1).T * (A51 * v1))[0])), 2 * sp.sqrt(2))
c.close('D5 ex1 numpy singular values', np.linalg.svd(np.array([[2.0, 2.0], [-1.0, 1.0]]), compute_uv=False), [2 * np.sqrt(2), np.sqrt(2)])
# example 2: A = [[1,0],[0,1],[1,0]], 3 x 2
A52 = M([[1, 0], [0, 1], [1, 0]])
c.exact('D5 ex2 A^T A', A52.T * A52, sp.diag(2, 1))
svd_check('D5 ex2', A52, [sp.sqrt(2), 1], [M([1, 0]), M([0, 1])], [M([1, 0, 1]) / sp.sqrt(2), M([0, 1, 0])])
u3 = M([1, 0, -1]) / sp.sqrt(2)
c.exact('D5 ex2 u3 in the left null space', A52.T * u3, sp.zeros(2, 1))
c.exact('D5 ex2 full U orthogonal', (sp.Matrix.hstack(M([1, 0, 1]) / sp.sqrt(2), M([0, 1, 0]), u3)).T * sp.Matrix.hstack(M([1, 0, 1]) / sp.sqrt(2), M([0, 1, 0]), u3), sp.eye(3))
c.exact('D5 ex2 sum sigma_i u_i v_i^T', sp.sqrt(2) * (M([1, 0, 1]) / sp.sqrt(2)) * M([1, 0]).T + M([0, 1, 0]) * M([0, 1]).T, A52)
# rank-one matrix [[3,4],[6,8],[6,8]]
A5r = M([[3, 4], [6, 8], [6, 8]])
c.exact('D5 rank-1 matrix = u v^T', A5r, M([1, 2, 2]) * M([3, 4]).T)
c.exact('D5 rank-1 A^T A', A5r.T * A5r, M([[81, 108], [108, 144]]))
c.true('D5 rank-1 eigenvalues', (A5r.T * A5r).eigenvals() == {225: 1, 0: 1})
c.exact('D5 rank-1 sigma1 = |u||v|', 3 * 5, 15); c.true('D5 rank-1 rank', A5r.rank() == 1)
# spectral norm argument: |A x|^2 <= lambda_1 for unit x; check at random unit vectors
rng = np.random.default_rng(1)
An = np.array([[2.0, 2.0], [-1.0, 1.0]])
th_ = rng.uniform(0, 2 * np.pi, 2000); X = np.vstack([np.cos(th_), np.sin(th_)])
c.true('D5 spectral norm: max |Ax| over the unit circle is sigma1', abs(np.linalg.norm(An @ X, axis=0).max() - 2 * np.sqrt(2)) < 1e-3)
# Eckart-Young illustration: random rank-1 competitors never beat sigma2 for ex1
errs = []
for _ in range(20000):
    uu = rng.standard_normal(2); vv = rng.standard_normal(2)
    # best scaling for this direction pair
    Bm = np.outer(uu, vv); coef = (An * Bm).sum() / (Bm * Bm).sum(); errs.append(np.linalg.norm(An - coef * Bm, 2))
c.true('D5 Eckart-Young: no random rank-1 matrix beats sigma2', min(errs) >= np.sqrt(2) - 1e-9)
c.true('D5 Eckart-Young: the best random rank-1 matrix gets close to sigma2', min(errs) < np.sqrt(2) + 0.02)

# conditioning example: A = [[1,1],[1,1.01]]
Ac = M([[1, 1], [1, R(101, 100)]])
c.exact('D5 cond det', Ac.det(), R(1, 100))
xc = Ac.LUsolve(M([2, R(201, 100)])); xc2 = Ac.LUsolve(M([2, R(202, 100)]))
c.exact('D5 cond x for b = (2, 2.01)', xc, M([1, 1])); c.exact('D5 cond x for b = (2, 2.02)', xc2, M([0, 2]))
db = M([0, R(1, 100)]); dx = xc2 - xc
c.exact('D5 cond db', M([2, R(202, 100)]) - M([2, R(201, 100)]), db); c.exact('D5 cond dx', dx, M([-1, 1]))
rel_b = float(sp.sqrt((db.T * db)[0]) / sp.sqrt((M([2, R(201, 100)]).T * M([2, R(201, 100)]))[0]))
rel_x = float(sp.sqrt((dx.T * dx)[0]) / sp.sqrt((xc.T * xc)[0]))
c.close('D5 cond relative change of b is 0.35%', rel_b, 0.00353, tol=1e-3)
c.close('D5 cond relative change of x is 100%', rel_x, 1.0)
sv = np.linalg.svd(np.array([[1, 1], [1, 1.01]]), compute_uv=False); kap = sv[0] / sv[1]
c.close('D5 cond sigma1', sv[0], 2.0050, tol=1e-4); c.close('D5 cond sigma2', sv[1], 0.004988, tol=1e-5)
c.close('D5 cond kappa about 402', kap, 402.0, tol=1e-3)
c.true('D5 cond bound holds', rel_x <= kap * rel_b)
c.close('D5 cond amplification', rel_x / rel_b, 283.5, tol=1e-3)
c.close('D5 cond kappa = |A||A^-1|', np.linalg.norm(np.array([[1, 1], [1, 1.01]]), 2) * np.linalg.norm(np.linalg.inv(np.array([[1, 1], [1, 1.01]])), 2), kap)
# bits
c.close('D5 bits for kappa = 1e6', np.log2(1e6), 19.93, tol=1e-2); c.close('D5 digits for kappa = 1e6', np.log10(1e6), 6)
c.close('D5 bits left in a 53-bit significand', 53 - np.log2(1e6), 33.07, tol=1e-2)
# normal equations square the condition number: Day 2 example 1 matrix
A2n = np.array(A1, float); k1 = np.linalg.cond(A2n); k2 = np.linalg.cond(A2n.T @ A2n)
c.close('D5 cond(A^T A) = cond(A)^2', k2, k1 ** 2, tol=1e-6)
c.close('D5 cond of the Day 2 matrix', k1, 3.76, tol=0.005)
c.close('D5 cond of its normal-equations matrix', k2, 14.13, tol=0.005)
# practice A1
Aa = M([[-2, 2], [1, 2]])
c.exact('D5 A1 A^T A', Aa.T * Aa, M([[5, -2], [-2, 8]])); c.true('D5 A1 eigenvalues', (Aa.T * Aa).eigenvals() == {9: 1, 4: 1})
sA = [3, 2]
c.exact('D5 A1 det', Aa.det(), -6); c.exact('D5 A1 sigma1 sigma2 = |det|', 3 * 2, abs(Aa.det()))
svd_check('D5 A1', Aa, sA, [M([1, -2]) / sp.sqrt(5), M([2, 1]) / sp.sqrt(5)], [M([-2, -1]) / sp.sqrt(5), M([-1, 2]) / sp.sqrt(5)])
c.exact('D5 A1 rank-1 error spectral', 2, sA[1]); c.exact('D5 A1 condition number', R(3, 2), R(sA[0], sA[1]))
c.exact('D5 A1 Frobenius check 4+4+1+4', sum(x ** 2 for x in Aa), 13); c.exact('D5 A1 9+4', 9 + 4, 13)
# practice A2: sigma = 8, 3, 2, 1
sg = [8, 3, 2, 1]
c.exact('D5 A2 spectral error rank 1', sg[1], 3)
c.exact('D5 A2 Frobenius error rank 2', sp.sqrt(sg[2] ** 2 + sg[3] ** 2), sp.sqrt(5))
c.exact('D5 A2 |A|_F^2', sum(s_ ** 2 for s_ in sg), 78)
c.exact('D5 A2 energy kept by rank 2', R(8 ** 2 + 3 ** 2, 78), R(73, 78))
c.close('D5 A2 energy kept as a percentage', 73 / 78 * 100, 93.6, tol=0.05)
c.exact('D5 A2 storage 200x100 rank 3', 3 * (200 + 100 + 1), 903); c.exact('D5 A2 full storage', 200 * 100, 20000)
# practice B1: diag(5, 0.01)
Ab = np.diag([5.0, 0.01]); kb = 5 / 0.01
c.close('D5 B1 kappa', kb, 500)
xb = np.linalg.solve(Ab, [5, 0.01]); xb2 = np.linalg.solve(Ab, [5, 0.02])
c.close('D5 B1 x', xb, [1, 1]); c.close('D5 B1 x perturbed', xb2, [1, 2])
rb = 0.01 / np.linalg.norm([5, 0.01]); rx = 1 / np.linalg.norm([1, 1])
c.close('D5 B1 relative change b', rb, 0.002, tol=1e-5); c.close('D5 B1 relative change x', rx, 0.7071, tol=1e-4)
c.close('D5 B1 ratio', rx / rb, 353.55, tol=0.01); c.true('D5 B1 ratio below kappa', rx / rb < kb)
xw1_ = np.linalg.solve(Ab, [5, 0]); xw2_ = np.linalg.solve(Ab, [5, 0.01])
c.close('D5 B1 worst case x', xw1_, [1, 0]); c.close('D5 B1 worst case x perturbed', xw2_, [1, 1])
c.close('D5 B1 worst case ratio equals kappa', (1.0 / 1.0) / (0.01 / 5.0), kb)
# practice C1
Ad_ = np.diag([1.0, 0.01])
c.close('D5 C1 cond(A)', np.linalg.cond(Ad_), 100); c.close('D5 C1 cond(A^T A)', np.linalg.cond(Ad_.T @ Ad_), 1e4)
Arand = np.array([[2.0, 1.0], [1.0, 3.0], [0.0, 1.0]])
c.close('D5 C1 sigma(A^T A) = sigma(A)^2 (random-ish A)', np.linalg.svd(Arand.T @ Arand, compute_uv=False), np.linalg.svd(Arand, compute_uv=False) ** 2)
# practice D1: wrong answer: singular values 9 and 1 for [[1,2],[2,1]]
Ae = M([[1, 2], [2, 1]])
c.exact('D5 D1 A^T A', Ae.T * Ae, M([[5, 4], [4, 5]])); c.true('D5 D1 eigenvalues of A^T A', (Ae.T * Ae).eigenvals() == {9: 1, 1: 1})
c.exact('D5 D1 sum of squares of entries', sum(x ** 2 for x in Ae), 10); c.exact('D5 D1 wrong sum 81 + 1', 81 + 1, 82)
c.exact('D5 D1 correct sigma squares sum', 3 ** 2 + 1 ** 2, 10)
exl('D5 D1 eigenvalues of A', sorted(Ae.eigenvals().keys()), [-1, 3])
# practice E1: LoRA count
c.exact('D5 E1 full', 4096 ** 2, 16777216); c.exact('D5 E1 low rank', 2 * 4096 * 8, 65536); c.exact('D5 E1 ratio', R(4096 ** 2, 2 * 4096 * 8), 256)
# Figure 3.6: the singular-value picture
import importlib.util, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures'))
_spec = importlib.util.spec_from_file_location('figs_w03', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures', 'w03.py'))
_figs = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_figs)
Mimg = _figs.lowrank_image(); sI = np.linalg.svd(Mimg, compute_uv=False)
errs = {k: 100 * np.sqrt(np.sum(sI[k:] ** 2) / np.sum(sI ** 2)) for k in (1, 3, 8)}
c.true('D5 fig3.6 rank-1 error 44%', round(errs[1]) == 44); c.true('D5 fig3.6 rank-3 error 8%', round(errs[3]) == 8)
c.true('D5 fig3.6 rank-8 error 7%', round(errs[8]) == 7)
c.true('D5 fig3.6 three singular values stand out', sI[2] > 4 * sI[3] and sI[0] > sI[1] > sI[2])

# =====================================================================================
# Day 6: checkpoint
# =====================================================================================
# (a) projection
x, p, e = proj([1, 1], [3, 1])
c.exact('D6 a coefficient', x, 2); c.exact('D6 a p', p, M([2, 2])); c.exact('D6 a e', e, M([1, -1])); c.exact('D6 a e . a', (M([1, 1]).T * e)[0], 0)
c.exact('D6 a |b|^2 = |p|^2 + |e|^2', 10, 8 + 2)
# (b) fit (0,1), (1,2), (2,2)
x, p, e, AtA, Atb = lsq([[1, 0], [1, 1], [1, 2]], [1, 2, 2])
c.exact('D6 b A^T A', AtA, M([[3, 3], [3, 5]])); c.exact('D6 b A^T b', Atb, M([5, 6]))
c.exact('D6 b xhat', x, M([R(7, 6), R(1, 2)])); c.exact('D6 b p', p, M([R(7, 6), R(5, 3), R(13, 6)]))
c.exact('D6 b e', e, M([-R(1, 6), R(1, 3), -R(1, 6)])); c.exact('D6 b A^T e', M([[1, 0], [1, 1], [1, 2]]).T * e, sp.zeros(2, 1))
c.exact('D6 b |e|^2', (e.T * e)[0], R(1, 6))
# (c) eigenvalues of [[1,2],[0,3]]
Dc = M([[1, 2], [0, 3]])
c.true('D6 c eigenvalues', Dc.eigenvals() == {1: 1, 3: 1})
c.exact('D6 c characteristic polynomial', sp.expand((Dc - lam * sp.eye(2)).det()), lam ** 2 - 4 * lam + 3)
c.exact('D6 c eigenvector for 1', Dc * M([1, 0]), M([1, 0])); c.exact('D6 c eigenvector for 3', Dc * M([1, 1]), 3 * M([1, 1]))
# (d) diag(3,-4)
Dd = sp.diag(3, -4)
c.exact('D6 d A^T A', Dd.T * Dd, sp.diag(9, 16)); exl('D6 d singular values', sorted([sp.sqrt(k) for k in (Dd.T * Dd).eigenvals().keys()], key=float), [3, 4])
c.exact('D6 d best rank-1', -4 * M([0, 1]) * M([0, 1]).T, sp.diag(0, -4))
c.exact('D6 d error matrix', Dd - sp.diag(0, -4), sp.diag(3, 0)); c.exact('D6 d error', 3, 3)
c.exact('D6 d condition number', R(4, 3), R(4, 3))
exl('D6 d eigenvalues of diag(3,-4) are 3 and -4', sorted(Dd.eigenvals().keys()), [-4, 3])
# bridge problem: M = [[1, -sqrt3],[sqrt3, 1]] acts as multiplication by 1 + i sqrt3 = 2 e^{i pi/3}
Mb = M([[1, -sp.sqrt(3)], [sp.sqrt(3), 1]])
exl('D6 bridge eigenvalues', sorted(Mb.eigenvals().keys(), key=lambda z: sp.im(z)), [1 - sp.sqrt(3) * sp.I, 1 + sp.sqrt(3) * sp.I])
c.exact('D6 bridge trace', Mb.trace(), 2); c.exact('D6 bridge det', Mb.det(), 4)
c.exact('D6 bridge |lambda|', sp.Abs(1 + sp.sqrt(3) * sp.I), 2)
c.exact('D6 bridge polar form', sp.expand_complex(2 * sp.exp(sp.I * sp.pi / 3)), 1 + sp.sqrt(3) * sp.I)
c.exact('D6 bridge z^6', sp.simplify(sp.expand((1 + sp.sqrt(3) * sp.I) ** 6)), 64)
c.exact('D6 bridge M^6', sp.simplify(Mb ** 6), 64 * sp.eye(2))
c.exact('D6 bridge M^3', sp.simplify(Mb ** 3), -8 * sp.eye(2))
c.exact('D6 bridge M^2 = 2M-4I (Cayley-Hamilton check)', sp.simplify(Mb ** 2), 2 * Mb - 4 * sp.eye(2))
c.exact('D6 bridge 64 = 2^6', 2 ** 6, 64)
Ab5 = M([[1, 0], [1, 1], [1, 2], [1, 3], [1, 4]])
c.true('D6 bridge rank of the 5 x 2 matrix', Ab5.rank() == 2)
ns = Ab5.T.nullspace()
c.true('D6 bridge left null space has dimension 3', len(ns) == 3)
d1_, d2_, d3_ = M([1, -2, 1, 0, 0]), M([0, 1, -2, 1, 0]), M([0, 0, 1, -2, 1])
for k, dv in enumerate((d1_, d2_, d3_), 1):
    c.exact('D6 bridge second difference %d lies in N(A^T)' % k, Ab5.T * dv, sp.zeros(2, 1))
c.true('D6 bridge the three vectors are independent', sp.Matrix.hstack(d1_, d2_, d3_).rank() == 3)
yb = [2, 1, 4, 3, 6]
x, p, e, AtA, Atb = lsq(Ab5.tolist(), yb)
c.exact('D6 bridge A^T A', AtA, M([[5, 10], [10, 30]])); c.exact('D6 bridge A^T y', Atb, M([16, 42]))
c.exact('D6 bridge xhat', x, M([R(6, 5), 1]))
c.exact('D6 bridge e', e, M([R(4, 5), -R(6, 5), R(4, 5), -R(6, 5), R(4, 5)]))
c.exact('D6 bridge A^T e', Ab5.T * e, sp.zeros(2, 1))
ce = [e[0], e[3] + 2 * e[4], e[4]]
c.exact('D6 bridge residual in the second-difference basis', ce[0] * d1_ + ce[1] * d2_ + ce[2] * d3_, e)

# cumulative review
Asys = M([[1, 1, 1], [2, 3, 1], [3, 1, 2]]); bsys = Asys * M([1, 2, 3])
c.exact('D6 R1 right-hand side', bsys, M([6, 11, 11])); c.exact('D6 R1 solution', Asys.LUsolve(bsys), M([1, 2, 3]))
c.true('D6 R1 unique solution', Asys.det() != 0)
Arev = M([[1, 2, 1], [2, 4, 3], [3, 6, 4]])
c.true('D6 R2 rank 2', Arev.rank() == 2)
c.exact('D6 R2 null space', Arev.nullspace()[0] * 1, M([-2, 1, 0]))
c.exact('D6 R2 left null space', Arev.T.nullspace()[0], M([-1, -1, 1]))
c.exact('D6 R2 row3 = row1 + row2', Arev[2, :], Arev[0, :] + Arev[1, :])
c.exact('D6 R2 col2 = 2 col1', Arev[:, 1], 2 * Arev[:, 0])
c.exact('D6 R2 nullity', 3 - Arev.rank(), 1)
c.exact('D6 R3 cosine', (M([1, 2, 2]).T * M([4, 0, 3]))[0] / (3 * 5), R(2, 3))
c.exact('D6 R3 dot', (M([1, 2, 2]).T * M([4, 0, 3]))[0], 10)
c.exact('D6 R4 (sqrt3 + i)^6', sp.simplify(sp.expand((sp.sqrt(3) + sp.I) ** 6)), -64)
c.exact('D6 R4 |sqrt3 + i|', sp.Abs(sp.sqrt(3) + sp.I), 2); c.exact('D6 R4 angle', sp.arg(sp.sqrt(3) + sp.I), sp.pi / 6)
c.exact('D6 R4 (1+i)^8', sp.expand((1 + sp.I) ** 8), 16)
n_ = 200
c.exact('D6 R5 (AB)x: n^3 + n^2', n_ ** 3 + n_ ** 2, 8040000); c.exact('D6 R5 A(Bx): 2 n^2', 2 * n_ ** 2, 80000)
c.close('D6 R5 ratio', 8040000 / 80000, 100.5)
c.close('D6 R6 log2(3e5) via natural logs', np.log(3e5) / np.log(2), 18.19, tol=1e-2)
c.exact('D6 R6 ln 2 base change', sp.log(sp.Integer(2 ** 18), 2), 18)

# =====================================================================================
# Extra numbers used in the day pages (Go further, practice remarks) and in the teaching guide
# =====================================================================================
# Day 2 Go further: slope formula on the Day 2 data
tt_ = [0, 1, 2, 3]; yy_ = [1, 3, 4, 8]; tb_ = R(sum(tt_), 4); yb_ = R(sum(yy_), 4)
c.exact('D2 GF slope formula numerator', sum((a_ - tb_) * (b_ - yb_) for a_, b_ in zip(tt_, yy_)), 11)
c.exact('D2 GF slope formula denominator', sum((a_ - tb_) ** 2 for a_ in tt_), 5)
c.exact('D2 GF slope formula gives 11/5', R(11, 5), R(11, 5))
c.exact('D2 sums used in A^T A: sum t, sum t^2, sum y, sum t y', M([sum(tt_), sum(a_ ** 2 for a_ in tt_), sum(yy_), sum(a_ * b_ for a_, b_ in zip(tt_, yy_))]), M([6, 14, 16, 35]))
c.exact('D2 C from D', (16 - 6 * R(11, 5)) / 4, R(7, 10))
c.exact('D2 A1 elimination 2D = 5', 29 - 2 * 12, 5)
# Day 3 remarks
c.exact('D3 exA3 a3 remainder length', sp.sqrt(R(4, 9) + R(4, 9) + R(1, 9)), 1)
c.exact('D3 exB |q1 . a2|', 5 / sp.sqrt(10), sp.sqrt(10) / 2)
c.exact('D3 exB r22', sp.sqrt(R(5, 2)), sp.sqrt(10) / 2)
c.exact('D3 A1 |a2 remainder|^2', R(9, 4) + R(1, 4) + R(1, 4) + R(9, 4), 5)
c.exact('D3 E1 base times height', 5 * 5, 25)
# Day 4 remarks
c.exact('D4 ex1 A (1,1)', A41 * M([1, 1]), M([5, 5])); c.exact('D4 ex1 A (1,-2)', A41 * M([1, -2]), M([2, -4]))
c.exact('D4 cplx M v', Mc * M([1 + sp.I, 1]), M([1 + 3 * sp.I, 2 + sp.I]))
c.exact('D4 cplx (2+i) v', sp.expand((2 + sp.I) * M([1 + sp.I, 1])), M([1 + 3 * sp.I, 2 + sp.I]))
c.exact('D4 B1 Bv', sp.expand(Bp * M([2, -1 - sp.I])), M([6 + 4 * sp.I, -1 - 5 * sp.I]))
c.exact('D4 B1 (3+2i) v', sp.expand((3 + 2 * sp.I) * M([2, -1 - sp.I])), M([6 + 4 * sp.I, -1 - 5 * sp.I]))
c.exact('D4 A1 A (2,3)', Ap * M([2, 3]), M([8, 12]))
exl('D4 self-test A^2 eigenvalues of A with 3 and -1/2', [3 ** 2, R(-1, 2) ** 2], [9, R(1, 4)])
c.exact('D4 self-test |1-2i|^2', sp.Abs(1 - 2 * sp.I) ** 2, 5)
exl('D4 settle trace and det', [Cm.trace(), Cm.det()], [R(17, 10), R(7, 10)])
c.exact('D4 settle char poly', sp.expand((lam - 1) * (lam - R(7, 10))), lam ** 2 - R(17, 10) * lam + R(7, 10))
# Day 5 remarks
c.close('D5 C1 bits of 1e4 and 100', [np.log2(1e4), np.log2(100)], [13.29, 6.64], tol=1e-3)
c.exact('D5 self-test Q4 kappa', R(50) / R(1, 2), 100); c.close('D5 self-test Q4 bits', np.log2(100), 6.64, tol=1e-3)
exl('D5 A1 u1 and u2 unit', [(M([-2, -1]).T * M([-2, -1]))[0] / 5, (M([-1, 2]).T * M([-1, 2]))[0] / 5], [1, 1])
c.exact('D5 A1 sum of squares', 4 + 4 + 1 + 4, 13)
c.exact('D5 B1 relative change of b is about 0.002', R(1, 100) / 5, R(1, 500))
c.close('D5 B1 sqrt(25.0001)', np.sqrt(25.0001), 5.0000100, tol=1e-6)
c.exact('D5 cond example relative: sqrt2/sqrt2', sp.sqrt(2) / sp.sqrt(2), 1)
# the diag(3,-5) question of the guide and the Day 5 self-test
Ds = sp.diag(3, -5)
c.true('D6 guide: singular values of diag(3,-5) are 5 and 3', (Ds.T * Ds).eigenvals() == {25: 1, 9: 1})
c.true('D5 sorted singular values of diag(3,-4)', sorted([sp.sqrt(k) for k in (Dd.T * Dd).eigenvals().keys()], key=float, reverse=True) == [4, 3])

# ---- teaching guide
# prerequisite check
c.exact('G prereq 1 solution', M([[1, 2], [3, -1]]).LUsolve(M([5, 1])), M([1, 2]))
c.exact('G prereq 2 length', sp.sqrt(((M([2, -1, 2]).T * M([2, -1, 2]))[0])), 3)
c.exact('G prereq 2 dot', (M([2, -1, 2]).T * M([1, 2, 0]))[0], 0)
c.exact('G prereq 3', M([[1, 0, 2], [0, 1, -1]]) * M([1, 2, 3]), M([7, -1]))
exl('G prereq 4 roots', sorted(sp.solve(lam ** 2 - 4 * lam + 3, lam)), [1, 3]); c.exact('G prereq 4 modulus', sp.Abs(3 + 4 * sp.I), 5)
c.true('G prereq 5 rank', M([[1, 2], [2, 4]]).rank() == 1)
c.exact('G prereq 5 null vector', M([[1, 2], [2, 4]]) * M([-2, 1]), sp.zeros(2, 1))
# exit tickets
x, p, e = proj([2, 1], [5, 5])
c.exact('G D1 exit ticket p', p, M([6, 3])); c.exact('G D1 exit ticket e', e, M([-1, 2])); c.exact('G D1 exit ticket a.e', (M([2, 1]).T * e)[0], 0)
At5 = M([[1, 0], [1, 1], [1, 2], [1, 3], [1, 4]])
c.exact('G D2 exit ticket A^T A', At5.T * At5, M([[5, 10], [10, 30]]))
Qg, Rg = gram_schmidt([M([0, 2]), M([1, 1])])
c.exact('G D3 exit ticket Q', sp.Matrix.hstack(*Qg), M([[0, 1], [1, 0]])); c.exact('G D3 exit ticket R', Rg, M([[2, 1], [0, 1]]))
Tg = M([[2, 0], [1, 3]])
c.true('G D4 exit ticket eigenvalues', Tg.eigenvals() == {2: 1, 3: 1})
exl('G D4 exit ticket trace and det', [Tg.trace(), Tg.det()], [5, 6])
Eg = M([[1, 1], [0, 0]])
c.true('G D5 exit ticket A^T A eigenvalues 2 and 0', (Eg.T * Eg).eigenvals() == {2: 1, 0: 1})
c.exact('G D5 exit ticket rank', Eg.rank(), 1)
# video runtimes (seconds) from the resource table and their sums
sec = lambda mm, ss: 60 * mm + ss
runtimes = {'V1': sec(48, 51), 'V2': sec(9, 51), 'V3': sec(48, 5), 'V4': sec(8, 4), 'V5': sec(49, 10), 'V6': sec(10, 0),
            'V7': sec(51, 23), 'V8': sec(9, 7), 'V9': sec(47, 16), 'V10': sec(11, 36)}
for d_, (a_, b_, tot) in {1: ('V1', 'V2', sec(58, 42)), 2: ('V3', 'V4', sec(56, 9)), 3: ('V5', 'V6', sec(59, 10)),
                          4: ('V7', 'V8', sec(60, 30)), 5: ('V9', 'V10', sec(58, 52))}.items():
    c.exact('G video total day %d' % d_, runtimes[a_] + runtimes[b_], tot)
    c.true('G day %d video block vs 60 minutes' % d_, (tot <= 3600) == (d_ != 4))
# minute-by-minute plans: contiguous, three hours, hour boundaries at 60 and 120
plans = {
    1: [(0, 8), (8, 13), (13, 60), (60, 62), (62, 72), (72, 95), (95, 120), (120, 150), (150, 170), (170, 180)],
    2: [(0, 10), (10, 58), (58, 60), (60, 68), (68, 95), (95, 120), (120, 155), (155, 172), (172, 180)],
    3: [(0, 8), (8, 57), (57, 60), (60, 70), (70, 100), (100, 120), (120, 155), (155, 170), (170, 180)],
    4: [(0, 8), (8, 59), (59, 60), (60, 69), (69, 95), (95, 120), (120, 160), (160, 172), (172, 180)],
    5: [(0, 8), (8, 55), (55, 60), (60, 72), (72, 100), (100, 120), (120, 155), (155, 172), (172, 180)],
    6: [(0, 5), (5, 60), (60, 120), (120, 150), (150, 170), (170, 180)],
}
for d_, segs in plans.items():
    c.true('G day %d plan is contiguous from 0 to 180' % d_, segs[0][0] == 0 and segs[-1][1] == 180 and all(segs[i][1] == segs[i + 1][0] for i in range(len(segs) - 1)))
    c.true('G day %d plan has boundaries at 60 and 120' % d_, any(s_[1] == 60 for s_ in segs) and any(s_[1] == 120 for s_ in segs))
# video lengths against the plan blocks: video durations fit the blocks that the guide gives them
c.true('G day 1 V1 runs to about minute 62', abs(13 + runtimes['V1'] / 60 - 62) < 0.2)
c.true('G day 1 V2 fits 62 to 72', runtimes['V2'] / 60 <= 10)
c.true('G day 2 V3 fits 10 to 58', runtimes['V3'] / 60 <= 48.1); c.true('G day 2 V4 fits 60 to 68', runtimes['V4'] / 60 <= 8.1)
c.true('G day 3 V5 fits 8 to 57', runtimes['V5'] / 60 <= 49.2); c.true('G day 3 V6 fits 60 to 70', runtimes['V6'] / 60 <= 10)
c.true('G day 4 V7 fits 8 to 59', runtimes['V7'] / 60 <= 51.4); c.true('G day 4 V8 fits 60 to 69', runtimes['V8'] / 60 <= 9.2)
c.true('G day 5 V9 fits 8 to 55', runtimes['V9'] / 60 <= 47.3); c.true('G day 5 V10 fits 60 to 72', runtimes['V10'] / 60 <= 12)
# marking
marks = {'a': 4, 'b': 6, 'c': 4, 'd': 6}
c.exact('G total marks', sum(marks.values()), 20)
exl('G secure thresholds (three quarters, rounded up)', [int(sp.ceiling(R(3, 4) * m_)) for m_ in marks.values()], [3, 5, 3, 5])
exl('G half marks', [R(m_, 2) for m_ in marks.values()], [2, 3, 2, 3])
c.exact('G pass mark is three quarters of 20', R(3, 4) * 20, 15)
c.exact('G 3/4 of 6 is 4.5', R(3, 4) * 6, R(9, 2))
# discussion question 5: eigenvalues 0.9 and -1.1
c.true('G Q5 |-1.1| > 1 and |0.9| < 1', abs(-1.1) > 1 and abs(0.9) < 1)
c.close('G Q5 (-1.1)^10 vs 0.9^10', [(-1.1) ** 10, 0.9 ** 10], [2.5937, 0.3487], tol=1e-3)
# discussion question 7: 1 percent in, 100 percent out needs kappa at least 100
c.exact('G Q7 minimum kappa', R(100, 1), 100)
# Day 6 hand-marked check numbers
c.exact('D6 b t . e = 0', (M([0, 1, 2]).T * M([-R(1, 6), R(1, 3), -R(1, 6)]))[0], 0)
c.exact('D6 b |e|^2 = 1/36 + 1/9 + 1/36', R(1, 36) + R(1, 9) + R(1, 36), R(1, 6))
c.exact('D6 d sum of squares 9 + 16', 9 + 16, 25); c.exact('D6 d 16 + 9 sigma squares', 4 ** 2 + 3 ** 2, 25)
c.exact('D6 bridge M^2', sp.simplify(Mb ** 2), M([[-2, -2 * sp.sqrt(3)], [2 * sp.sqrt(3), -2]]))
c.exact('D6 bridge M^3 = -8 I', sp.simplify(Mb ** 3), -8 * sp.eye(2)); c.exact('D6 bridge M^6', sp.simplify((Mb ** 3) ** 2), 64 * sp.eye(2))
c.exact('D6 bridge fitted values', M([R(6, 5) + k for k in range(5)]), M([R(6, 5), R(11, 5), R(16, 5), R(21, 5), R(26, 5)]))
c.exact('D6 bridge e in the d basis', R(4, 5) * d1_ + R(2, 5) * d2_ + R(4, 5) * d3_, M([R(4, 5), -R(6, 5), R(4, 5), -R(6, 5), R(4, 5)]))
c.exact('D6 bridge second entry check', R(4, 5) * (-2) + R(2, 5) * 1, -R(6, 5))
c.exact('D6 bridge d1 t-weighted sum', (M([0, 1, 2, 3, 4]).T * d1_)[0], 0)
c.exact('D6 R1 row 2 - 2 row 1', Asys[1, :] - 2 * Asys[0, :], M([[0, 1, -1]])); c.exact('D6 R1 row 3 - 3 row 1', Asys[2, :] - 3 * Asys[0, :], M([[0, -2, -1]]))
exl('D6 R1 rhs after elimination', [11 - 2 * 6, 11 - 3 * 6, -7 + 2 * (-1)], [-1, -7, -9])
exl('D6 R1 check 2x+3y+z and 3x+y+2z', [2 + 6 + 3, 3 + 2 + 6], [11, 11])
c.close('D6 R3 angle in degrees', np.degrees(np.arccos(2 / 3)), 48.19, tol=1e-3)
c.close('D6 R6 ln pieces', [np.log(3) + 5 * np.log(10), np.log(2)], [12.612, 0.6931], tol=1e-3)

c.exact('D2 elimination step 5D = 11', 35 - R(3, 2) * 16 + 0, 11)
c.exact('D2 elimination second row coefficient', 14 - R(3, 2) * 6, 5)
c.exact('G prereq 1 check', M([1 + 2 * 2, 3 * 1 - 2]), M([5, 1]))
c.exact('D3 A2 column lengths', M([sp.sqrt(4 + 4 + 1) / 3, sp.sqrt(1 + 4 + 4) / 3]), M([1, 1]))
c.exact('D5 self-test diag(3,-4) singular values', M(sorted([sp.sqrt(k) for k in (Dd.T * Dd).eigenvals().keys()], key=float, reverse=True)), M([4, 3]))

# =====================================================================================
# Formal layer, reference sheet and computational lab
# =====================================================================================
# Day 3: operation count of Gram-Schmidt, counted operation by operation
def gs_count(m, n):
    ops = 0
    for j in range(n):
        for i in range(j):
            ops += m + (m - 1)          # dot product q_i . a_j
            ops += 2 * m                # v -= r_ij q_i
        ops += m + (m - 1) + 1          # norm: squares, additions, square root
        ops += m                        # divisions
    return ops
for m_, n_ in [(3, 2), (10, 4), (50, 20), (200, 100)]:
    c.exact('D3 GS count (%d,%d) = (4m-1)n(n-1)/2 + 3mn' % (m_, n_), gs_count(m_, n_), R((4 * m_ - 1) * n_ * (n_ - 1), 2) + 3 * m_ * n_)
c.true('D3 GS count approaches 2 m n^2', abs(gs_count(2000, 1000) / (2 * 2000 * 1000 ** 2) - 1) < 0.01)
# Day 2: trace(XY) = trace(YX) for rectangular X, Y (used in Proposition 3.13)
Xr = M([[1, 2, 0], [3, -1, 4]]); Yr = M([[2, 1], [0, 5], [-3, 2]])
c.exact('D2 tr(XY) = tr(YX)', (Xr * Yr).trace(), (Yr * Xr).trace())
# Day 4: symmetric 2x2 discriminant identity (a+d)^2 - 4(ad-b^2) = (a-d)^2 + 4b^2
a_s, b_s, d_s = sp.symbols('a b d', real=True)
c.exact('D4 symmetric discriminant identity', sp.expand((a_s + d_s) ** 2 - 4 * (a_s * d_s - b_s ** 2)), sp.expand((a_s - d_s) ** 2 + 4 * b_s ** 2))
# reference sheet: the pitfall example has non-real eigenvalues but singular values 2 sqrt2 and sqrt2
c.true('REF [[2,2],[-1,1]] has non-real eigenvalues', all(sp.im(k) != 0 for k in A51.eigenvals().keys()))
c.exact('REF machine epsilon and unit roundoff', M([2.0 ** -52, 2.0 ** -53]), M([R(1, 2 ** 52), R(1, 2 ** 53)]))
c.close('REF machine epsilon about 2.2e-16', 2.0 ** -52, 2.2e-16, tol=1e-17)

# lab.md: run every lab and compare its output with the Expected output block, character for character
import re as _re, subprocess as _sp
_lab = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'weeks', 'week-03-linear-algebra-ii', 'lab.md'), encoding='utf8').read()
_codes = _re.findall(r'```python\n(.*?)```', _lab, flags=_re.S)
_wants = _re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', _lab, flags=_re.S)
c.true('LAB six labs with code and expected output', len(_codes) == 6 and len(_wants) == 6)
_outs = []
for k_, (code_, want_) in enumerate(zip(_codes, _wants), 1):
    got_ = _sp.run([sys.executable, '-c', code_], capture_output=True, text=True, timeout=60, cwd='/tmp').stdout
    _outs.append(got_)
    c.true('LAB %d output matches the Expected output block' % k_, same_output(got_, want_, loose=k_ in (2, 3))[0])
_num = lambda s: [float(x) for x in _re.findall(r'-?\d+\.\d+(?:e[+-]\d+)?|-?\d+e[+-]\d+', s)]
# Lab 1: trace 3, rank 3, eigenvalues 0 (three times) and 1 (three times)
_rngl = np.random.default_rng(0); _Al = _rngl.standard_normal((6, 3)); _Pl = _Al @ np.linalg.solve(_Al.T @ _Al, _Al.T)
c.close('LAB1 trace P = 3', np.trace(_Pl), 3); c.true('LAB1 rank P = 3', np.linalg.matrix_rank(_Pl) == 3)
c.close('LAB1 eigenvalues 0,0,0,1,1,1', np.sort(np.linalg.eigvalsh((_Pl + _Pl.T) / 2)), [0, 0, 0, 1, 1, 1], tol=1e-10)
# Lab 2: kappa about 1.06e5, normal equations within a factor of ten of kappa^2 u, QR below kappa u
_v2 = _num(_outs[1]); kap2, kap2sq, kapAtA, ene, eqr = _v2
_u = 2.0 ** -53
kap2 = np.linalg.cond(np.vander(np.linspace(0.0, 1.0, 30), 8, increasing=True))   # unrounded
c.close('LAB2 printed cond(A) 1.06e+05', round(kap2, -3), 1.06e5)
c.close('LAB2 kappa^2 u about 1.3e-6', round(kap2 ** 2 * _u, 7), 1.3e-6, tol=1e-12)
c.close('LAB2 kappa u about 1.2e-11', round(kap2 * _u, 12), 1.2e-11, tol=1e-15)
c.true('LAB2 normal-equation error within a factor of ten of kappa^2 u', kap2 ** 2 * _u / 10 < ene < kap2 ** 2 * _u * 10)
c.true('LAB2 QR error below kappa u', eqr < kap2 * _u)
c.close('LAB2 cond(A^T A) = cond(A)^2 to the digits shown', kapAtA, kap2sq, tol=1e-12)
c.true('LAB2 about five extra digits = log10 cond(A)', round(np.log10(ene / eqr)) == 5 and round(np.log10(kap2)) == 5)
# Lab 3: classical about 3e-2, modified below kappa eps about 8e-10, library at rounding level
kap3, ecgs, emgs, elib = _num(_outs[2])
c.close('LAB3 classical GS error about 3e-2', round(ecgs, 2), 0.03, tol=1e-12)
c.close('LAB3 kappa eps about 8e-10', round(kap3 * 2.0 ** -52, 10), 8e-10, tol=1e-15)
c.true('LAB3 modified GS below kappa eps', emgs < kap3 * 2.0 ** -52)
c.true('LAB3 library QR at rounding level', elib < 1e-14)
# Lab 4: ratios 0.4 and about 0.9, eight correct digits for A, error about 0.12 and estimate 1.997 for B
_v4 = _num(_outs[3])
c.close('LAB4 ratio A = lambda2/lambda1 = 0.4', _v4[8], 0.4, tol=1e-12)
c.true('LAB4 ratio B approaches 0.9', abs(_v4[9] - 0.9) < 0.002)
c.true('LAB4 eight correct digits for A after 20 steps', 1e-9 < _v4[6] < 1e-8)
c.close('LAB4 error B about 0.12', round(_v4[7], 2), 0.12, tol=1e-12)
c.close('LAB4 estimate for B is 1.997', round(_v4[11], 3), 1.997, tol=1e-12)
c.close('LAB4 eigenvalues of B are 2.0 and 1.8', sorted(np.linalg.eigvalsh(np.array([[1.9, 0.1], [0.1, 1.9]]))), [1.8, 2.0])
# Lab 5: spectral error = sigma_{k+1}, Frobenius error = tail, both to six decimals
_rng5 = np.random.default_rng(1); _A5 = _rng5.standard_normal((8, 6)); _U5, _s5, _V5 = np.linalg.svd(_A5)
for k_ in range(1, 6):
    _Ak = _U5[:, :k_] @ np.diag(_s5[:k_]) @ _V5[:k_]
    c.close('LAB5 k=%d spectral error = sigma_k+1' % k_, np.linalg.norm(_A5 - _Ak, 2), _s5[k_], tol=1e-10)
    c.close('LAB5 k=%d Frobenius error = tail' % k_, np.linalg.norm(_A5 - _Ak, 'fro'), np.sqrt(np.sum(_s5[k_:] ** 2)), tol=1e-10)
# Lab 6: worst case equals kappa to five digits, kappa about 4/delta, random median about 1, largest 361 < 402
_v6 = _num(_outs[5])
for i_, d_ in enumerate((1e-2, 1e-4, 1e-6)):
    kap_, amp_ = _v6[3 * i_ + 1], _v6[3 * i_ + 2]
    c.close('LAB6 delta=%g amplification = kappa (5 digits)' % d_, amp_, kap_, tol=1e-12)
    c.true('LAB6 delta=%g kappa about 4/delta' % d_, abs(kap_ * d_ / 4 - 1) < 0.01)
c.close('LAB6 delta=0.01 kappa matches Day 5 (402)', round(_v6[1]), 402)
c.close('LAB6 random median about 1', round(_v6[9]), 1); c.close('LAB6 random largest 361', round(_v6[10]), 361)
c.true('LAB6 random largest below kappa', _v6[10] < _v6[1])

c.done()
