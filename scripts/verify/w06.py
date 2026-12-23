"""Verification for Week 6. Every number in the new lesson material is recomputed here."""
import warnings
import numpy as np, sympy as sp
from _check import Checker
c = Checker(6)
R = sp.Rational
M = sp.Matrix

def fd_grad(F, x, d=1e-6):
    """Central-difference gradient of a scalar function F on an array of any shape."""
    x = np.array(x, dtype=float); g = np.zeros_like(x)
    for i in np.ndindex(x.shape):
        p = x.copy(); p[i] += d; q = x.copy(); q[i] -= d
        g[i] = (F(p) - F(q)) / (2 * d)
    return g

def fd_jac(f, x, d=1e-6):
    x = np.array(x, dtype=float)
    cols = []
    for k in range(len(x)):
        e = np.zeros(len(x)); e[k] = d
        cols.append((f(x + e) - f(x - e)) / (2 * d))
    return np.column_stack(cols)

# =============================== Day 1: vector derivatives and the Jacobian
x1, x2, x3 = sp.symbols('x1 x2 x3')
f = M([x1**2, x1 * x2**2, x2**3 - x1])
Jf = f.jacobian([x1, x2])
c.exact('D1 J symbolic', Jf, M([[2 * x1, 0], [x2**2, 2 * x1 * x2], [-1, 3 * x2**2]]))
J0 = Jf.subs({x1: 2, x2: 1})
c.exact('D1 J at (2,1)', J0, M([[4, 0], [1, 4], [-1, 3]]))
c.exact('D1 f(2,1)', f.subs({x1: 2, x2: 1}), M([4, 2, -1]))
h = M([R(1, 10), -R(1, 10)])
c.exact('D1 J h', J0 * h, M([R(4, 10), -R(3, 10), -R(4, 10)]))
c.exact('D1 linear prediction', M([4, 2, -1]) + J0 * h, M([R(44, 10), R(17, 10), -R(14, 10)]))
fex = f.subs({x1: R(21, 10), x2: R(9, 10)})
c.exact('D1 exact f(2.1,0.9)', fex, M([R(441, 100), R(1701, 1000), -R(1371, 1000)]))
errs1 = [abs(v) for v in fex - (M([4, 2, -1]) + J0 * h)]
c.true('D1 errors between 0.001 and 0.03', min(errs1) >= R(1, 1000) and max(errs1) <= R(3, 100))
c.exact('D1 |h|^2', h.dot(h), R(2, 100))
fn = lambda x: np.array([x[0]**2, x[0] * x[1]**2, x[1]**3 - x[0]])
c.close('D1 jacobian_fd python block', fd_jac(fn, [2., 1.]), [[4, 0], [1, 4], [-1, 3]], 1e-6)
# quadratic form, example 1
A = M([[3, -1], [4, 2]]); xv = M([2, -1])
X = sp.Matrix([x1, x2])
q = sp.expand((X.T * A * X)[0])
c.exact('D1 ex1 expansion', q, 3 * x1**2 + 3 * x1 * x2 + 2 * x2**2)
c.exact('D1 ex1 gradient symbolic', M([sp.diff(q, x1), sp.diff(q, x2)]), M([6 * x1 + 3 * x2, 3 * x1 + 4 * x2]))
c.exact('D1 ex1 A+A^T', A + A.T, M([[6, 3], [3, 4]]))
c.exact('D1 ex1 gradient', (A + A.T) * xv, M([9, 2]))
c.exact('D1 ex1 wrong 2Ax', 2 * A * xv, M([14, 12]))
An = np.array([[3, -1], [4, 2.]])
c.close('D1 ex1 FD', fd_grad(lambda v: v @ An @ v, [2, -1]), [9, 2], 1e-6)
# Figure 6.1 geometry: g(x) = (x1 + x2^2/2, x2 - x1^2/2) near (1,1)
gm = M([x1 + x2**2 / 2, x2 - x1**2 / 2]); Jg = gm.jacobian([x1, x2]).subs({x1: 1, x2: 1})
c.exact('D1 fig J', Jg, M([[1, 1], [-1, 1]])); c.exact('D1 fig det', Jg.det(), 2)
# finite-difference step size claims
def cd(fun, x, d): return (fun(x + d) - fun(x - d)) / (2 * d)
errs = {d: abs(cd(np.sin, 1.0, d) - np.cos(1.0)) for d in [1e-1, 1e-3, 1e-5, 1e-6, 1e-13, 1e-14]}
c.true('D1 error falls from step 1e-1 to 1e-3 to 1e-5', errs[1e-1] > errs[1e-3] > errs[1e-5])
c.true('D1 step 1e-13 is worse than 1e-6', errs[1e-13] > errs[1e-6])
c.true('D1 step 1e-6 error below 1e-9', errs[1e-6] < 1e-9)
c.true('D1 step 1e-14 is worse than 1e-6', errs[1e-14] > errs[1e-6])
# Proposition 6.7: central-difference bound M d^2 / 6 (sin, third derivative at most 1)
c.true('D1 Prop 6.7 bound', all(abs(cd(np.sin, 1.0, d) - np.cos(1.0)) <= d**2 / 6 for d in [0.5, 0.1, 0.01]))
p0, p1, p2, dlt = sp.symbols('p0 p1 p2 dlt')
phi = lambda t: p0 + p1 * t + p2 * t**2
c.exact('D1 Prop 6.7 exact for degree two', sp.simplify((phi(dlt) - phi(-dlt)) / (2 * dlt)), p1)
# Theorem 6.5 and Corollary 6.6 on a random non-symmetric matrix
rng1 = np.random.default_rng(1); Ar, xr, hr = rng1.normal(size=(4, 4)), rng1.normal(size=4), rng1.normal(size=4)
c.close('D1 Thm 6.5 exact expansion', (xr + hr) @ Ar @ (xr + hr), xr @ Ar @ xr + ((Ar + Ar.T) @ xr) @ hr + hr @ Ar @ hr)
c.true('D1 Thm 6.5 remainder bound', abs(hr @ Ar @ hr) <= np.linalg.norm(Ar, 2) * (hr @ hr) + 1e-12)
c.true('D1 Cor 6.6 non-symmetric fails', not np.allclose((Ar + Ar.T) @ xr, 2 * Ar @ xr))
Aq = np.array([[1., 2.], [0., -3.]]); xq = np.array([0.3, 1.1])
fq = lambda v: v @ Aq @ v
c.close('D1 quadratic FD exact for a large step', fd_grad(fq, xq, 0.5), (Aq + Aq.T) @ xq, 1e-9)
# practice A1
a1 = M([x1 * x2 * x3, x1**2 + x3]).jacobian([x1, x2, x3]).subs({x1: 1, x2: 2, x3: 3})
c.exact('D1 A1', a1, M([[6, 3, 2], [2, 0, 1]]))
# A2
xa, ca = np.array([3., 1.]), np.array([1., -2.])
c.close('D1 A2', 2 * (xa - ca), [4, 6]); c.close('D1 A2 FD', fd_grad(lambda v: (v - ca) @ (v - ca), xa), [4, 6], 1e-6)
# B1 and D1
B = M([[0, 2], [-1, 1]]); qb = sp.expand((X.T * B * X)[0])
c.exact('D1 B1 expansion', qb, x1 * x2 + x2**2)
c.exact('D1 B1 gradient', (B + B.T) * M([1, 3]), M([3, 7]))
c.exact('D1 B1 A+A^T', B + B.T, M([[0, 1], [1, 2]]))
fb = sp.lambdify((x1, x2), qb)
c.exact('D1 B1 central diff 1', (R(fb(R(3, 2), 3)) - R(fb(R(1, 2), 3))), 3)
c.exact('D1 B1 f(1.5,3), f(0.5,3)', M([R(fb(R(3, 2), 3)), R(fb(R(1, 2), 3))]), M([R(27, 2), R(21, 2)]))
c.exact('D1 B1 f(1,3.5), f(1,2.5)', M([R(fb(1, R(7, 2))), R(fb(1, R(5, 2)))]), M([R(63, 4), R(35, 4)]))
c.exact('D1 B1 central diff 2', R(fb(1, R(7, 2))) - R(fb(1, R(5, 2))), 7)
c.exact('D1 D1 wrong answer', 2 * B * M([1, 3]), M([12, 4]))
# C1
Ac = np.array([[1, -1], [2, 0.]]); xc = np.array([.5, .5])
Jc = np.diag(1 - np.tanh(Ac @ xc)**2) @ Ac
c.close('D1 C1 Ax', Ac @ xc, [0, 1]); c.close('D1 C1 sech^2(1)', 1 - np.tanh(1.0)**2, 0.41997, 1e-5)
c.close('D1 C1 J', Jc, [[1, -1], [0.83995, 0]], 1e-5)
c.close('D1 C1 FD', fd_jac(lambda v: np.tanh(Ac @ v), xc), Jc, 1e-8)
# E1
Ae = np.array([[2, 0], [1, 1], [0, 3.]]); be = np.array([1, 2, 3.]); xe = np.array([1, 2.])
re = Ae @ xe - be
c.close('D1 E1 Ax', Ae @ xe, [2, 3, 6]); c.close('D1 E1 r', re, [1, 1, 3]); c.close('D1 E1 A^T r', Ae.T @ re, [3, 10])
c.close('D1 E1 gradient', 2 * Ae.T @ re, [6, 20]); c.close('D1 E1 FD', fd_grad(lambda v: np.sum((Ae @ v - be)**2), xe), [6, 20], 1e-6)
# Go further: Jacobian of x/|x|
xs = sp.Matrix([x1, x2, x3]); nrm = sp.sqrt(x1**2 + x2**2 + x3**2)
Jn = (xs / nrm).jacobian([x1, x2, x3]); Jform = (sp.eye(3) - xs * xs.T / nrm**2) / nrm
c.exact('D1 GF x/|x| Jacobian', (Jn - Jform).subs({x1: 1, x2: 2, x3: 2}), sp.zeros(3, 3))
c.exact('D1 GF symmetric part', (A + A.T) / 2, M([[3, R(3, 2)], [R(3, 2), 2]]))


# =============================== Day 2: derivatives with respect to a matrix
Am = M([[1, 2], [3, 4]]); Bm = M([[0, 1], [-1, 2]])
c.exact('D2 inner product entrywise', sum(a * b for a, b in zip(Am, Bm)), 7)
c.exact('D2 A^T B', Am.T * Bm, M([[-3, 7], [-4, 10]]))
c.exact('D2 trace form', (Am.T * Bm).trace(), 7)
def mgrad(F, W, d=1e-6): return fd_grad(F, W, d)
# Example 1
u, v = np.array([1., 2.]), np.array([3., -1., 0.])
c.close('D2 ex1 gradient', np.outer(u, v), [[3, -1, 0], [6, -2, 0]])
Wr = np.random.default_rng(0).normal(size=(2, 3))
c.close('D2 ex1 FD', mgrad(lambda W: u @ W @ v, Wr), np.outer(u, v), 1e-8)
# Example 2
W2 = np.array([[2., 1.], [0., 3.]]); x2v = np.array([1., -1.]); y2v = np.array([0., 2.])
r2 = W2 @ x2v - y2v
c.close('D2 ex2 Wx', W2 @ x2v, [1, -3]); c.close('D2 ex2 r', r2, [1, -5]); c.close('D2 ex2 f', r2 @ r2, 26)
c.close('D2 ex2 gradient', 2 * np.outer(r2, x2v), [[2, -2], [-10, 10]])
c.close('D2 ex2 FD (python block)', mgrad(lambda W: np.sum((W @ x2v - y2v)**2), W2), 2 * np.outer(r2, x2v), 1e-6)
# Figure 6.2
rf, xf = np.array([2., -1., 3.]), np.array([1., 0., -2., 1.])
c.close('D2 fig outer product', np.outer(rf, xf), [[2, 0, -4, 2], [-1, 0, 2, -1], [3, 0, -6, 3]])
c.true('D2 fig rank one', np.linalg.matrix_rank(np.outer(rf, xf)) == 1)
c.close('D2 fig third column is -2 r', np.outer(rf, xf)[:, 2], -2 * rf)
# Example 3
W3 = np.array([[1., 2.], [0., 1.]]); C3 = np.array([[0., 1.], [2., 1.]])
c.close('D2 ex3 W-C', W3 - C3, [[1, 1], [-2, 0]]); c.close('D2 ex3 f', np.sum((W3 - C3)**2), 6)
c.close('D2 ex3 gradient', 2 * (W3 - C3), [[2, 2], [-4, 0]])
c.close('D2 ex3 FD', mgrad(lambda W: np.sum((W - C3)**2), W3), 2 * (W3 - C3), 1e-6)
# Example 4
A4 = np.array([[1., 0., 2.], [3., 1., -1.]])
c.close('D2 ex4 A^T', A4.T, [[1, 3], [0, 1], [2, -1]])
c.close('D2 ex4 FD', mgrad(lambda W: np.trace(A4 @ W), np.zeros((3, 2))), A4.T, 1e-8)
# practice A1, A2
c.close('D2 A1', np.outer([2, -1], [1, 0, 3]), [[2, 0, 6], [-1, 0, -3]])
A2m = np.array([[2., 1.], [0., -1.], [1., 3.]])
c.close('D2 A2', A2m.T, [[2, 0, 1], [1, -1, 3]])
c.close('D2 A2 FD', mgrad(lambda W: np.trace(A2m @ W), np.zeros((2, 3))), A2m.T, 1e-8)
c.true('D2 A2 entry (1,2) is A[2,1]=0', A2m[1, 0] == 0)
# B1
Wb = np.array([[1., 2.], [0., 1.], [3., 0.]]); xb = np.array([2., 1.]); yb = np.array([1., 1., 4.])
rb = Wb @ xb - yb
c.close('D2 B1 Wx', Wb @ xb, [4, 1, 6]); c.close('D2 B1 r', rb, [3, 0, 2]); c.close('D2 B1 f', rb @ rb, 13)
c.close('D2 B1 gradient', 2 * np.outer(rb, xb), [[12, 6], [0, 0], [8, 4]])
c.close('D2 B1 FD', mgrad(lambda W: np.sum((W @ xb - yb)**2), Wb, 0.5), 2 * np.outer(rb, xb), 1e-9)
dd = sp.symbols('dd')
c.exact('D2 B1 central difference formula', sp.simplify(((2 + 2 * dd)**2 - (2 - 2 * dd)**2) / (2 * dd)), 8)
# C1
Wc = np.array([[1., 0., 2.], [-1., 1., 3.]]); Ac = np.array([[1., 2., 0.], [0., 1., 1.], [1., 0., 2.]])
c.close('D2 C1 A+A^T', Ac + Ac.T, [[2, 2, 1], [2, 2, 1], [1, 1, 4]])
c.close('D2 C1 gradient', Wc @ (Ac + Ac.T), [[4, 4, 9], [3, 3, 12]])
c.close('D2 C1 f', np.trace(Wc.T @ Wc @ Ac), 29)
c.close('D2 C1 FD', mgrad(lambda W: np.trace(W.T @ W @ Ac), Wc), Wc @ (Ac + Ac.T), 1e-6)
# D1
Wd = np.array([[1., 0., 1.], [0., 2., 1.]]); xd = np.array([2., -1., 1.]); yd = np.array([1., 0.])
rd = Wd @ xd - yd
c.close('D2 D1 Wx', Wd @ xd, [3, -1]); c.close('D2 D1 r', rd, [2, -1])
c.close('D2 D1 gradient', 2 * np.outer(rd, xd), [[8, -4, 4], [-4, 2, -2]])
c.true('D2 D1 wrong shape', (2 * np.outer(xd, rd)).shape == (3, 2))
c.close('D2 D1 FD', mgrad(lambda W: np.sum((W @ xd - yd)**2), Wd), 2 * np.outer(rd, xd), 1e-6)
# E1
We = np.array([[1., 0.], [0., 2.]]); xs_ = [np.array([1., 1.]), np.array([2., 0.])]; ys_ = [np.array([0., 1.]), np.array([1., 0.])]
Ge = sum(2 * np.outer(We @ a - b, a) for a, b in zip(xs_, ys_))
c.close('D2 E1 residuals', [We @ xs_[0] - ys_[0], We @ xs_[1] - ys_[1]], [[1, 1], [1, 0]])
c.close('D2 E1 gradient', Ge, [[6, 2], [2, 2]])
Xe = np.array(xs_); Re = np.array([We @ a - b for a, b in zip(xs_, ys_)])
c.close('D2 E1 matrix form 2 R^T X', 2 * Re.T @ Xe, Ge)
c.close('D2 E1 FD', mgrad(lambda W: sum(np.sum((W @ a - b)**2) for a, b in zip(xs_, ys_)), We), Ge, 1e-6)
# self-test
c.exact('D2 self-test 1', sum(a * b for a, b in zip(M([[1, 0], [2, 3]]), M([[2, 1], [0, -1]]))), -1)
# Proposition 6.10, Lemma 6.11 and Propositions 6.14 to 6.17 on random matrices
rng2 = np.random.default_rng(2)
P_, Q_ = rng2.normal(size=(2, 3)), rng2.normal(size=(3, 2))
c.close('D2 Prop 6.10 cyclic trace', np.trace(P_ @ Q_), np.trace(Q_ @ P_))
c.close('D2 Prop 6.10 trace form', np.sum(P_ * P_), np.trace(P_.T @ P_))
c.true('D2 Lemma 6.11', all(np.linalg.norm(a @ b) <= np.linalg.norm(a) * np.linalg.norm(b) + 1e-12
                            for a, b in ((rng2.normal(size=(3, 4)), rng2.normal(size=(4, 2))) for _ in range(200))))
Wg, xg2, yg2 = rng2.normal(size=(3, 4)), rng2.normal(size=4), rng2.normal(size=3)
c.close('D2 Prop 6.15 on random data', mgrad(lambda W: np.sum((W @ xg2 - yg2)**2), Wg), 2 * np.outer(Wg @ xg2 - yg2, xg2), 1e-6)
c.true('D2 Prop 6.15 rank one', np.linalg.matrix_rank(2 * np.outer(Wg @ xg2 - yg2, xg2)) == 1)
Xk, Wk, Tk = rng2.normal(size=(2, 6)), rng2.normal(size=(5, 6)), rng2.normal(size=(2, 5))
c.true('D2 rank at most k for k examples', np.linalg.matrix_rank(2 * (Xk @ Wk.T - Tk).T @ Xk) <= 2)
# go further: gradient of g(Wx) with g = sum of fourth powers
c.close('D2 GF grad of g(Wx)', mgrad(lambda W: np.sum((W @ xg2)**4), Wg), np.outer(4 * (Wg @ xg2)**3, xg2), 1e-6)


# =============================== Day 3: chain rule on a computational graph
X_, Y_ = sp.symbols('X Y')
F1 = (X_ * Y_ + Y_)**2
sub = {X_: 3, Y_: 2}
u_, v_ = 3 * 2, 3 * 2 + 2
c.exact('D3 ex1 forward u,v,f', M([u_, v_, v_**2]), M([6, 8, 64]))
vbar = 2 * v_; ubar = vbar; xbar = ubar * 2; ybar = ubar * 3 + vbar * 1
c.exact('D3 ex1 adjoints', M([vbar, ubar, xbar, ybar]), M([16, 16, 32, 64]))
c.exact('D3 ex1 direct df/dx', sp.diff(F1, X_).subs(sub), 32); c.exact('D3 ex1 direct df/dy', sp.diff(F1, Y_).subs(sub), 64)
c.exact('D3 ex1 factorised form', sp.expand(F1 - Y_**2 * (X_ + 1)**2), 0)
c.exact('D3 ex1 df/dx formula', sp.diff(F1, X_).subs(sub), 2 * 4 * 4); c.exact('D3 ex1 df/dy formula', sp.diff(F1, Y_).subs(sub), 2 * 2 * 16)
c.exact('D3 ex1 forgetting the path gives 48', 16 * 3, 48)
# Example 2: sigmoid neuron
zz = sp.symbols('zz'); sg = 1 / (1 + sp.exp(-zz))
c.exact('D3 sigma prime = sigma(1-sigma)', sp.simplify(sp.diff(sg, zz) - sg * (1 - sg)), 0)
c.exact('D3 sigma(0)', sg.subs(zz, 0), R(1, 2)); c.exact('D3 sigma prime(0)', sp.diff(sg, zz).subs(zz, 0), R(1, 4))
w_, x_, b_, t_ = R(1, 2), 2, -1, 1
m_ = w_ * x_; z_ = m_ + b_; a_ = R(1, 2); L_ = (a_ - t_)**2
c.exact('D3 ex2 forward', M([m_, z_, a_, L_]), M([1, 0, R(1, 2), R(1, 4)]))
abar = 2 * (a_ - t_); zbar = abar * a_ * (1 - a_)
c.exact('D3 ex2 adjoints', M([abar, zbar, zbar, zbar * x_, zbar * w_]), M([-1, R(-1, 4), R(-1, 4), R(-1, 2), R(-1, 8)]))
wS, xS, bS = sp.symbols('wS xS bS')
LS = (1 / (1 + sp.exp(-(wS * xS + bS))) - 1)**2
ss = {wS: R(1, 2), xS: 2, bS: -1}
c.exact('D3 ex2 symbolic dL/dw', sp.simplify(sp.diff(LS, wS).subs(ss)), R(-1, 2))
c.exact('D3 ex2 symbolic dL/dx', sp.simplify(sp.diff(LS, xS).subs(ss)), R(-1, 8))
c.exact('D3 ex2 symbolic dL/db', sp.simplify(sp.diff(LS, bS).subs(ss)), R(-1, 4))
lossn = lambda w, x, b: (1 / (1 + np.exp(-(w * x + b))) - 1)**2
dl = 1e-6
c.close('D3 ex2 python block dL/dw', (lossn(.5 + dl, 2, -1) - lossn(.5 - dl, 2, -1)) / (2 * dl), -0.5, 1e-6)
c.close('D3 ex2 python block dL/dx', (lossn(.5, 2 + dl, -1) - lossn(.5, 2 - dl, -1)) / (2 * dl), -0.125, 1e-6)
c.close('D3 ex2 python block dL/db', (lossn(.5, 2, -1 + dl) - lossn(.5, 2, -1 - dl)) / (2 * dl), -0.25, 1e-6)
# elementwise tanh VJP
xt = np.array([0., 1.]); yb = np.array([2., 3.])
c.close('D3 tanh vjp', yb * (1 - np.tanh(xt)**2), [2, 3 * 0.41997], 1e-4)
c.close('D3 tanh vjp = J^T ybar', np.diag(1 - np.tanh(xt)**2).T @ yb, yb * (1 - np.tanh(xt)**2))
c.close('D3 3*sech^2(1)', 3 * (1 - np.tanh(1.0)**2), 1.2599, 1e-4)
# counting
def chain_costs(n):
    return (1 * n * n + 1 * n * n, n * n * n + 1 * n * n)
c.true('D3 n=1000 costs', chain_costs(1000) == (2000000, 1001000000))
c.true('D3 C1 costs', (1 * 50 * 50 + 1 * 50 * 20, 50 * 50 * 20 + 1 * 50 * 20) == (3500, 51000))
c.true('D3 C1 ratio about 15', 14 < 51000 / 3500 < 15)
# A1
pA, qA = 3 + 1, 3 - 1
c.exact('D3 A1 forward', M([pA, qA, pA * qA]), M([4, 2, 8]))
c.exact('D3 A1 adjoints', M([qA + pA, qA - pA]), M([6, -2]))
c.exact('D3 A1 direct', M([sp.diff(X_**2 - Y_**2, X_), sp.diff(X_**2 - Y_**2, Y_)]).subs({X_: 3, Y_: 1}), M([6, -2]))
# A2
xA, yA = 1., 2.
s_ = xA * yA; t2 = np.exp(s_); u2 = 1 + t2; f2 = np.log(u2)
ub = 1 / u2; tb = ub; sb = tb * t2
c.close('D3 A2 forward', [s_, t2, u2, f2], [2, 7.3891, 8.3891, 2.1269], 1e-4)
c.close('D3 A2 adjoints', [ub, tb, sb, sb * yA, sb * xA], [0.11920, 0.11920, 0.88080, 1.7616, 0.8808], 1e-4)
c.close('D3 A2 sigma(2)', 1 / (1 + np.exp(-2)), sb)
c.close('D3 A2 FD', fd_grad(lambda v: np.log(1 + np.exp(v[0] * v[1])), [1, 2]), [sb * yA, sb * xA], 1e-6)
# B1
w = np.array([1., -2.]); xx = np.array([3., 1.]); bb = 0.5; tt = 2.
zb = w @ xx + bb; ab = max(0, zb); Lb = (ab - tt)**2
c.close('D3 B1 forward', [zb, ab, Lb], [1.5, 1.5, 0.25])
zbar = 2 * (ab - tt) * (zb > 0)
c.close('D3 B1 adjoints', [2 * (ab - tt), zbar, zbar * 1, *(zbar * xx), *(zbar * w)], [-1, -1, -1, -3, -1, -1, 2])
Lrelu = lambda p: (max(0, p[0] * p[2] + p[1] * p[3] + p[4]) - tt)**2
c.close('D3 B1 FD', fd_grad(Lrelu, [1, -2, 3, 1, 0.5]), [-3, -1, -1, 2, -1][:0] + [-3, -1, -1, 2, -1], 1e-6)
zb2 = w @ xx - 2
c.true('D3 B1 b=-2 switches off', zb2 == -1 and max(0, zb2) == 0)
c.close('D3 B1 b=-2 FD gradient zero', fd_grad(lambda p: (max(0, p[0] * p[2] + p[1] * p[3] + p[4]) - tt)**2, [1, -2, 3, 1, -2]), np.zeros(5), 1e-6 if False else 1e-4)
# D1
xs3 = sp.symbols('xs3'); c.exact('D3 D1 direct', sp.diff(xs3 * xs3**2, xs3).subs(xs3, 3), 27)
c.exact('D3 D1 two paths', M([3**2, 3, 3**2 + 3 * 2 * 3, 3 * 3**2]), M([9, 3, 27, 27]))
# E1
xe = np.array([1., 2.]); ye = np.array([2., 3.]); we = 1.
re = we * xe - ye
c.close('D3 E1 residual', re, [-1, -1]); c.close('D3 E1 adjoint of w', np.sum(re * xe), -3)
ws = sp.symbols('ws'); fe = ((ws - 2)**2 + (2 * ws - 3)**2) / 2
c.exact('D3 E1 f prime', sp.diff(fe, ws), 5 * ws - 8); c.exact('D3 E1 f prime at 1', sp.diff(fe, ws).subs(ws, 1), -3)
# go further: sin(x) x^2 at 1
xg = sp.symbols('xg'); c.exact('D3 GF derivative', sp.diff(sp.sin(xg) * xg**2, xg).subs(xg, 1), sp.cos(1) + 2 * sp.sin(1))
# Theorem 6.20: a reverse pass written from Definition 6.18, on a graph where one parent feeds another
def reverse(parents, rules, derivs, inputs):
    vals = list(inputs)
    for k in range(len(inputs), len(parents)):
        vals.append(rules[k](*[vals[i] for i in parents[k]]))
    bar = [0.0] * len(vals); bar[-1] = 1.0
    for k in range(len(vals) - 1, len(inputs) - 1, -1):
        for i, dv in zip(parents[k], derivs[k](*[vals[j] for j in parents[k]])):
            bar[i] += bar[k] * dv
    return vals, bar
par = {2: (0, 1), 3: (2, 1), 4: (3,), 0: (), 1: ()}
rul = {2: lambda a, b: a * b, 3: lambda u, y: u + y, 4: lambda v: v**2}
der = {2: lambda a, b: (b, a), 3: lambda u, y: (1.0, 1.0), 4: lambda v: (2 * v,)}
vals_, bar_ = reverse(par, rul, der, [3.0, 2.0])
c.close('D3 Thm 6.20 values', vals_, [3, 2, 6, 8, 64]); c.close('D3 Thm 6.20 adjoints', bar_, [32, 64, 16, 16, 1])
# Proposition 6.26: cost of the two orders, counted
def order_costs(n, K):
    return K * n * n, (K - 1) * n**3 + n * n
c.true('D3 Prop 6.26 K=2 n=1000', order_costs(1000, 2) == (2000000, 1001000000))


# =============================== Day 4: backpropagation through a linear layer
X4 = np.array([[1., 2., 0.], [-1., 1., 3.]]); W4 = np.array([[1., -1.], [0., 2.], [2., 1.]]); T4 = np.array([[0., 2.], [4., 6.]])
Y4 = X4 @ W4; G4 = Y4 - T4
L4 = lambda X, W: 0.5 * np.sum((X @ W - T4)**2)
c.close('D4 ex1 Y', Y4, [[1, 3], [5, 6]]); c.close('D4 ex1 G', G4, [[1, 1], [1, 0]]); c.close('D4 ex1 L', L4(X4, W4), 1.5)
c.close('D4 ex1 dW', X4.T @ G4, [[0, 1], [3, 2], [3, 0]]); c.close('D4 ex1 dX', G4 @ W4.T, [[0, 2, 3], [1, 0, 2]])
c.close('D4 ex1 dW FD', fd_grad(lambda V: L4(X4, V), W4), X4.T @ G4, 1e-8)
c.close('D4 ex1 dX FD', fd_grad(lambda V: L4(V, W4), X4), G4 @ W4.T, 1e-8)
c.true('D4 python block error tiny', np.abs(X4.T @ G4 - fd_grad(lambda V: L4(X4, V), W4)).max() < 1e-8)
c.close('D4 ex1 entry dW11', G4[0, 0] * X4[0, 0] + G4[1, 0] * X4[1, 0], 0)
c.close('D4 ex1 bias gradient', G4.T @ np.ones(2), [2, 1])
Lb = lambda b: 0.5 * np.sum((X4 @ W4 + np.outer(np.ones(2), b) - T4)**2)
c.close('D4 ex1 bias FD', fd_grad(Lb, np.zeros(2)), [2, 1], 1e-8)
# shapes and counts
n, d, m = 5, 4, 3
c.true('D4 shapes n=5,d=4,m=3', (np.zeros((n, m)) @ np.zeros((d, m)).T).shape == (5, 4) and (np.zeros((n, d)).T @ np.zeros((n, m))).shape == (4, 3))
c.true('D4 count 60', n * d * m == 60); c.true('D4 A1 counts', 7 * 5 * 3 == 105 and 3 * 7 * 5 == 105)
# two-layer network
X5 = np.array([[1., 2.], [-1., 1.]]); W1 = np.array([[2., -1., 1.], [1., 1., -1.]]); W2 = np.array([[1.], [-1.], [2.]]); T5 = np.array([[0.], [-1.]])
H = X5 @ W1; A = np.maximum(H, 0); Y5 = A @ W2; R5 = Y5 - T5
c.close('D4 net H', H, [[4, 1, -1], [-1, 2, -2]]); c.close('D4 net A', A, [[4, 1, 0], [0, 2, 0]])
c.close('D4 net Y', Y5, [[3], [-2]]); c.close('D4 net residual', R5, [[3], [-1]]); c.close('D4 net L', 0.5 * np.sum(R5**2), 5)
dW2 = A.T @ R5; dA = R5 @ W2.T; mask = (H > 0).astype(float); dH = dA * mask; dW1 = X5.T @ dH; dX5 = dH @ W1.T
c.close('D4 net dW2', dW2, [[12], [1], [0]]); c.close('D4 net dA', dA, [[3, -3, 6], [-1, 1, -2]])
c.close('D4 net mask', mask, [[1, 1, 0], [0, 1, 0]]); c.close('D4 net dH', dH, [[3, -3, 0], [0, 1, 0]])
c.close('D4 net dW1', dW1, [[3, -4, 0], [6, -5, 0]]); c.close('D4 net dX', dX5, [[9, 0], [-1, 1]])
L5 = lambda X, W1, W2: 0.5 * np.sum((np.maximum(X @ W1, 0) @ W2 - T5)**2)
c.close('D4 net FD dW1', fd_grad(lambda V: L5(X5, V, W2), W1), dW1, 1e-6)
c.close('D4 net FD dW2', fd_grad(lambda V: L5(X5, W1, V), W2), dW2, 1e-6)
c.close('D4 net FD dX', fd_grad(lambda V: L5(V, W1, W2), X5), dX5, 1e-6)
c.true('D4 net hidden pre-activations are away from 0', np.abs(H).min() >= 1)
# Week 5 connection
Xl = np.array([[1., 1.], [1., -1.], [0., 1.]]); yl = np.array([2., 2., 3.]); wl = np.array([1., 2.])
rl = Xl @ wl - yl
c.close('D4 W5 Xw', Xl @ wl, [3, -1, 2]); c.close('D4 W5 r', rl, [1, -3, -1]); c.close('D4 W5 X^T r', Xl.T @ rl, [-2, 3])
c.close('D4 W5 gradient', 2 * Xl.T @ rl, [-4, 6]); c.close('D4 W5 FD', fd_grad(lambda w: np.sum((Xl @ w - yl)**2), wl), [-4, 6], 1e-6)
Xls = M(Xl.astype(int).tolist()); yls = M([2, 2, 3])
wstar = (Xls.T * Xls).LUsolve(Xls.T * yls)
c.exact('D4 W5 least-squares solution', wstar, M([2, 1]))
rs = Xls * wstar - yls
c.exact('D4 W5 residual at solution', rs, M([1, -1, -2]))
c.exact('D4 W5 X^T r = 0', Xls.T * rs, M([0, 0]))
# practice A2
XA = np.array([[1., 2.], [3., 0.]]); WA = np.array([[2., 1.], [0., -1.]]); GA = np.array([[1., 0.], [-1., 2.]])
c.close('D4 A2 dW', XA.T @ GA, [[-2, 6], [2, 0]]); c.close('D4 A2 dX', GA @ WA.T, [[2, 0], [0, -2]])
# practice B1
XB = np.array([[1., 0.], [2., 1.]]); WB = np.array([[1., -1.], [0., 2.]]); TB = np.array([[1., 0.], [1., 3.]])
LB = lambda X, W: np.sum((X @ W - TB)**2)
GB = 2 * (XB @ WB - TB)
c.close('D4 B1 XW-T', XB @ WB - TB, [[0, -1], [1, -3]]); c.close('D4 B1 L', LB(XB, WB), 11)
c.close('D4 B1 G', GB, [[0, -2], [2, -6]]); c.close('D4 B1 dW', XB.T @ GB, [[4, -14], [2, -6]]); c.close('D4 B1 dX', GB @ WB.T, [[2, -4], [8, -12]])
c.close('D4 B1 FD dW', fd_grad(lambda V: LB(XB, V), WB), XB.T @ GB, 1e-6); c.close('D4 B1 FD dX', fd_grad(lambda V: LB(V, WB), XB), GB @ WB.T, 1e-6)
# practice C1
n, d, h, m = 6, 4, 5, 2
c.true('D4 C1 shapes', (np.zeros((n, h)).T @ np.zeros((n, m))).shape == (5, 2) and (np.zeros((n, d)).T @ np.zeros((n, m)) @ np.zeros((h, m)).T).shape == (4, 5))
XC = np.array([[1., 2.]]); W1C = np.array([[1., 0., -1.], [2., 1., 0.]]); W2C = np.array([[1.], [-1.], [2.]])
HC = XC @ W1C; YC = HC @ W2C; GC = 2 * (YC - 3)
c.close('D4 C1 H', HC, [[5, 2, -1]]); c.close('D4 C1 Y', YC, [[1]]); c.close('D4 C1 L', (YC - 3)**2, [[4]]); c.close('D4 C1 G', GC, [[-4]])
c.close('D4 C1 dW2', HC.T @ GC, [[-20], [-8], [4]]); c.close('D4 C1 dW1', XC.T @ GC @ W2C.T, [[-4, 4, -8], [-8, 8, -16]])
LC = lambda W1, W2: np.sum((XC @ W1 @ W2 - 3)**2)
c.close('D4 C1 FD dW1', fd_grad(lambda V: LC(V, W2C), W1C), XC.T @ GC @ W2C.T, 1e-6)
c.close('D4 C1 FD dW2', fd_grad(lambda V: LC(W1C, V), W2C), HC.T @ GC, 1e-6)
# practice E1
GE = np.array([[1., -2.], [0., 3.], [2., 1.]])
c.close('D4 E1 bias gradient', GE.T @ np.ones(3), [3, 2])
XE = np.random.default_rng(3).normal(size=(3, 4)); WE = np.random.default_rng(4).normal(size=(4, 2)); bE = np.array([0.5, -1.])
Xt = np.hstack([XE, np.ones((3, 1))]); Wt = np.vstack([WE, bE])
c.close('D4 E1 augmented layer equals layer with bias', Xt @ Wt, XE @ WE + np.outer(np.ones(3), bE))
c.close('D4 E1 last row of Xt^T G', (Xt.T @ GE)[-1], GE.T @ np.ones(3))
# D1 shapes
c.true('D4 D1 shapes', (np.zeros((3, 4)) @ np.zeros((2, 4)).T).shape == (3, 2))
# Go further: sum of outer products
c.close('D4 GF sum of outer products', sum(np.outer(X4[i], G4[i]) for i in range(2)), X4.T @ G4)
# Theorem 6.28, Proposition 6.30 and Proposition 6.31 on random data with a non-quadratic loss
rng4 = np.random.default_rng(6)
Xr4, Wr4, br4 = rng4.normal(size=(4, 3)), rng4.normal(size=(3, 2)), rng4.normal(size=2)
ell = lambda Y: np.sum(np.sin(Y) + Y**4 / 10)
Gr4 = np.cos(Xr4 @ Wr4 + br4) + 0.4 * (Xr4 @ Wr4 + br4)**3
c.close('D4 Thm 6.28 dW', fd_grad(lambda V: ell(Xr4 @ V + br4), Wr4), Xr4.T @ Gr4, 1e-6)
c.close('D4 Thm 6.28 dX', fd_grad(lambda V: ell(V @ Wr4 + br4), Xr4), Gr4 @ Wr4.T, 1e-6)
c.close('D4 Prop 6.30 db', fd_grad(lambda b: ell(Xr4 @ Wr4 + b), br4), Gr4.sum(axis=0), 1e-6)


# =============================== Day 5: stable softmax, streaming softmax, quantization, STE
with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    # overflow thresholds
    c.close('D5 ln max double', np.log(np.finfo(np.float64).max), 709.78, 0.01)
    c.close('D5 ln max single', np.log(float(np.finfo(np.float32).max)), 88.72, 0.01)
    c.close('D5 ln max half', np.log(float(np.finfo(np.float16).max)), 11.09, 0.01)
    c.true('D5 half max 65504', float(np.finfo(np.float16).max) == 65504.0)
    c.true('D5 max double ~1.8e308', 1.79e308 < np.finfo(np.float64).max < 1.80e308)
    c.true('D5 max single ~3.4e38', 3.40e38 < float(np.finfo(np.float32).max) < 3.41e38)
    c.true('D5 exp(709) finite, exp(710) inf', np.isfinite(np.exp(709.0)) and np.isinf(np.exp(710.0)))
    c.true('D5 half: exp(11) finite about 5.99e4', np.isfinite(np.exp(np.float16(11.0))) and abs(float(np.exp(np.float16(11.0))) - 5.99e4) < 200)
    c.true('D5 half: exp(11.1) inf', np.isinf(np.exp(np.float16(11.1))))
    c.true('D5 single: exp(88) finite, exp(89) inf', np.isfinite(np.exp(np.float32(88.0))) and np.isinf(np.exp(np.float32(89.0))))
    c.true('D5 overflow from the exponent range 2^1024, 2^128, 2^16', abs(1024 * np.log(2) - 709.78) < 0.01 and abs(128 * np.log(2) - 88.72) < 0.01 and abs(16 * np.log(2) - 11.09) < 0.01)
    # naive failures
    xo = np.array([710., 709., 705.]); naive = np.exp(xo) / np.exp(xo).sum()
    c.true('D5 naive softmax gives nan', np.isnan(naive[0]) and naive[1] == 0 and naive[2] == 0)
    xu = np.array([-1000., -1001.]); nu = np.exp(xu) / np.exp(xu).sum()
    c.true('D5 naive softmax underflow gives nan', np.all(np.isnan(nu)))
    c.true('D5 naive lse of (-1000,-1001) is -inf', np.log(np.sum(np.exp([-1000., -1001.]))) == -np.inf)
    c.close('D5 logaddexp', np.logaddexp(-1000., -1001.), -1000 + np.log(1 + np.exp(-1)))
    c.close('D5 lse(-1000,-1001)', -1000 + np.log(1 + np.exp(-1)), -999.6867, 1e-4)
    c.true('D5 round half to even', list(np.round([0.5, 1.5, 2.5])) == [0., 2., 2.])
def stable(x):
    x = np.asarray(x, float); m = x.max(); e = np.exp(x - m); return e / e.sum(), m + np.log(e.sum())
# Example 1
p1, l1 = stable([710, 709, 705])
c.close('D5 ex1 exps', np.exp([0, -1, -5]), [1, 0.367879, 0.006738], 1e-6)
c.close('D5 ex1 sum', np.exp([0, -1, -5]).sum(), 1.374617, 1e-6); c.close('D5 ex1 softmax', p1, [0.727475, 0.267623, 0.004902], 1e-6)
c.close('D5 ex1 softmax sums to 1', p1.sum(), 1)
# shift invariance
xs5 = np.array([0.3, -1.2, 2.0]); c.close('D5 shift invariance', stable(xs5 + 7.5)[0], stable(xs5)[0])
# Example 2
p2, l2 = stable([0, 2, 3])
c.close('D5 ex2 exps', np.exp([-3, -1, 0]), [0.049787, 0.367879, 1], 1e-6); c.close('D5 ex2 sum', np.exp([-3, -1, 0]).sum(), 1.417667, 1e-6)
c.close('D5 ex2 lse', l2, 3.349012, 1e-6); c.close('D5 ex2 softmax', p2, [0.035119, 0.259496, 0.705385], 1e-6)
c.close('D5 ex2 upper bound 3+ln3', 3 + np.log(3), 4.0986, 1e-4); c.true('D5 ex2 bounds', 3 <= l2 <= 3 + np.log(3))
c.close('D5 ex2 log-softmax', np.array([0, 2, 3]) - l2, [-3.349, -1.349, -0.349], 1e-3)
c.close('D5 ex2 gradient of lse is softmax', fd_grad(lambda v: stable(v)[1], [0, 2, 3]), p2, 1e-6)
Jsm = np.diag(p2) - np.outer(p2, p2)
c.close('D5 ex2 softmax Jacobian row 1', Jsm[0], [0.033886, -0.009113, -0.024772], 1e-6); c.close('D5 ex2 rows sum to zero', Jsm.sum(1), np.zeros(3), 1e-12)
c.close('D5 ex2 Jacobian by FD', fd_jac(lambda v: stable(v)[0], np.array([0., 2., 3.])), Jsm, 1e-8)
c.true('D5 ex2 Jacobian symmetric', np.allclose(Jsm, Jsm.T))
# symbolic check of the Jacobian formula and of grad lse
xsym = sp.symbols('s1 s2 s3'); Z = sum(sp.exp(t) for t in xsym); ps = [sp.exp(t) / Z for t in xsym]
for i in range(3):
    for j in range(3):
        c.exact('D5 softmax Jacobian entry %d%d' % (i, j), sp.diff(ps[i], xsym[j]), ps[i] * ((1 if i == j else 0) - ps[j]))
# streaming
def stream(x):
    m, d, rows = -np.inf, 0.0, []
    for v in x:
        mn = max(m, v); d = d * np.exp(m - mn) + np.exp(v - mn); m = mn; rows.append((m, d))
    return rows
st = stream([2, 5, 1, 5, 3])
c.close('D5 ex3 m', [r[0] for r in st], [2, 5, 5, 5, 5]); c.close('D5 ex3 d', [r[1] for r in st], [1, 1.049787, 1.068103, 2.068103, 2.203438], 1e-6)
c.close('D5 ex3 direct sum', np.exp(np.array([2, 5, 1, 5, 3.]) - 5).sum(), st[-1][1])
c.close('D5 ex3 d2 formula', np.exp(-3) + 1, 1.049787, 1e-6); c.close('D5 ex3 d3', np.exp(-3) + 1 + np.exp(-4), 1.068103, 1e-6)
c.close('D5 ex3 d5 expression', np.exp(-3) + 1 + np.exp(-4) + 1 + np.exp(-2), 2.203438, 1e-6)
c.close('D5 ex3 final softmax equals stable', np.exp(np.array([2, 5, 1, 5, 3.]) - 5) / st[-1][1], stable([2, 5, 1, 5, 3])[0])
long = np.random.default_rng(5).normal(0, 300, 1000)
c.close('D5 stream equals stable on a long row', stream(long)[-1][1], np.exp(long - long.max()).sum())
def merge(a, b):
    m = max(a[0], b[0]); return m, a[1] * np.exp(a[0] - m) + b[1] * np.exp(b[0] - m)
sA, sB = stream([1, 4])[-1], stream([3, 1])[-1]
c.close('D5 merge summaries', [*sA, *sB], [4, 1.049787, 3, 1.135335], 1e-6)
c.close('D5 merge result', merge(sA, sB), [4, 1.467455], 1e-6)
c.close('D5 merge direct', np.exp(np.array([1, 4, 3, 1.]) - 4).sum(), 1.467455, 1e-6)
# quantizer
S, Z, qmin, qmax = 0.5, 2, 0, 7
def quant(r): return np.clip(np.round(np.asarray(r, float) / S) + Z, qmin, qmax)
def deq(q): return S * (q - Z)
c.close('D5 S from range', (2.5 - (-1)) / 7, 0.5); c.close('D5 Z from range', -(-1) / 0.5, 2)
c.close('D5 grid', deq(np.arange(8)), [-1, -0.5, 0, 0.5, 1, 1.5, 2, 2.5])
c.close('D5 unclipped range', [S * (qmin - Z - 0.5), S * (qmax - Z + 0.5)], [-1.25, 2.75])
c.close('D5 zero maps to Z', quant(0.0), Z)
for r, qw, rh in [(1.3, 5, 1.5), (-0.74, 1, -0.5), (3.0, 7, 2.5)]:
    c.close('D5 ex4 q for %g' % r, quant(r), qw); c.close('D5 ex4 rhat for %g' % r, deq(quant(r)), rh)
c.close('D5 ex4 r/S', [1.3 / S, -0.74 / S, 3.0 / S], [2.6, -1.48, 6.0])
c.close('D5 ex4 errors', [abs(1.3 - 1.5), abs(-0.74 + 0.5), abs(3.0 - 2.5)], [0.2, 0.24, 0.5])
rr = np.random.default_rng(0).uniform(-1.25, 2.75, 100000)
c.true('D5 python block: bound holds in unclipped range', np.abs(rr - deq(quant(rr))).max() <= S / 2 + 1e-12)
c.true('D5 error exceeds S/2 outside', abs(3.0 - deq(quant(3.0))) > S / 2)
c.close('D5 tie 0.25', [quant(0.25), abs(0.25 - deq(quant(0.25)))], [2, 0.25])
c.close('D5 8-bit recipe', [4 / 255, round(1 / (4 / 255))], [0.0156863, 64], 1e-6)
# STE example 5
def ste(S=0.25, t=0.2, eta=0.1, w=0.8, steps=300):
    out = []
    for _ in range(steps):
        y = S * np.round(w / S); g = 2 * (y - t); out.append((w, w / S, y, g)); w = w - eta * g
    return np.array(out)
tr = ste()
c.close('D5 ex5 w', tr[:7, 0], [0.8, 0.69, 0.58, 0.52, 0.46, 0.40, 0.34], 1e-9)
c.close('D5 ex5 w/S', tr[:7, 1], [3.2, 2.76, 2.32, 2.08, 1.84, 1.6, 1.36], 1e-9)
c.close('D5 ex5 y', tr[:7, 2], [0.75, 0.75, 0.5, 0.5, 0.5, 0.5, 0.25]); c.close('D5 ex5 g', tr[:7, 3], [1.1, 1.1, 0.6, 0.6, 0.6, 0.6, 0.1], 1e-9)
c.close('D5 ex5 new w after step 6', tr[7, 0], 0.33, 1e-9)
c.close('D5 ex5 cycle of five from step 24', tr[24:, 0], np.resize([0.16, 0.15, 0.14, 0.13, 0.12], len(tr) - 24), 1e-9)
c.close('D5 ex5 y in the cycle', tr[24:, 2], np.resize([0.25, 0.25, 0.25, 0.25, 0.0], len(tr) - 24))
c.true('D5 ex5 nearest grid value is 0.25', abs(0.25 - 0.2) < abs(0.0 - 0.2) and abs(0.25 - 0.2) < abs(0.5 - 0.2))
c.close('D5 ex5 boundary 0.125', 0.5 * 0.25, 0.125)
c.close('D5 fig STE path (9 points) agrees', ste(steps=9)[:, 0][:3], [0.8, 0.69, 0.58], 1e-9)
# practice A1
pA, lA = stable([900, 898, 897])
c.close('D5 A1 exps', np.exp([0, -2, -3]), [1, 0.135335, 0.049787], 1e-6); c.close('D5 A1 sum', np.exp([0, -2, -3]).sum(), 1.185122, 1e-6)
c.close('D5 A1 softmax', pA, [0.843795, 0.114195, 0.042010], 1e-6); c.close('D5 A1 lse', lA, 900.169846, 1e-6)
# A2
for r, qw, rh, er in [(-0.6, 1, -0.5, 0.1), (2.2, 6, 2.0, 0.2), (2.9, 7, 2.5, 0.4)]:
    c.close('D5 A2 q for %g' % r, quant(r), qw); c.close('D5 A2 rhat for %g' % r, deq(quant(r)), rh); c.close('D5 A2 error for %g' % r, abs(r - deq(quant(r))), er, 1e-9)
c.close('D5 A2 r/S', [-0.6 / S, 2.2 / S, 2.9 / S], [-1.2, 4.4, 5.8])
# B1
sb = stream([0, 3, 3, 1]); c.close('D5 B1 m', [r[0] for r in sb], [0, 3, 3, 3]); c.close('D5 B1 d', [r[1] for r in sb], [1, 1.049787, 2.049787, 2.185122], 1e-6)
c.close('D5 B1 direct', np.exp(np.array([0, 3, 3, 1.]) - 3).sum(), 2.185122, 1e-6)
# C1
sA, sB = stream([7, 4])[-1], stream([8, 10])[-1]
c.close('D5 C1 summaries', [*sA, *sB], [7, 1.049787, 10, 1.135335], 1e-6); c.close('D5 C1 merge', merge(sA, sB), [10, 1.187601], 1e-6)
c.close('D5 C1 direct', np.exp(np.array([7, 4, 8, 10.]) - 10).sum(), 1.187601, 1e-6)
c.close('D5 C1 lse of blocks', [stable([7, 4])[1], stable([8, 10])[1]], [7.048587, 10.126928], 1e-6)
c.close('D5 C1 lse of the pair', stable([stable([7, 4])[1], stable([8, 10])[1]])[1], stable([7, 4, 8, 10])[1])
c.close('D5 C1 lse value', stable([7, 4, 8, 10])[1], 10.171934, 1e-6)
# D1
c.close('D5 D1 student value', np.log(1 + np.exp(-2)), 0.1269, 1e-4); c.close('D5 D1 correct', stable([500, 498])[1], 500.1269, 1e-4)
# E1
S1 = 0.1; w0 = 0.47; y0 = S1 * np.round(w0 / S1); g0 = 2 * (y0 - 0.2); w1 = w0 - 0.5 * g0
c.close('D5 E1 y', y0, 0.5); c.close('D5 E1 g', g0, 0.6); c.close('D5 E1 new w', w1, 0.17); c.close('D5 E1 new y', S1 * np.round(w1 / S1), 0.2)
c.close('D5 E1 w/S', w0 / S1, 4.7)
# Theorem 6.36 bounds and Proposition 6.34 on random rows
rng5 = np.random.default_rng(7)
ok = True
for _ in range(200):
    x_ = rng5.normal(0, 50, size=6); p_, l_ = stable(x_)
    ok &= x_.max() <= l_ <= x_.max() + np.log(6) + 1e-12 and 1 <= np.exp(x_ - x_.max()).sum() <= 6
c.true('D5 Thm 6.36 bounds', ok)
c.close('D5 Prop 6.34 lse shift', stable(xs5 + 7.5)[1], stable(xs5)[1] + 7.5)
# Theorem 6.42 (ii): the bound S/2 holds exactly on the stated interval, for two tie rules
for name, rnd in [('even', np.round), ('up', lambda t: np.floor(t + 0.5))]:
    qz = lambda r: np.clip(rnd(r / S) + Z, qmin, qmax)
    grid_r = np.arange(-32, 57) / 16.0 * 1.0
    inside = (grid_r >= -1.25) & (grid_r <= 2.75)
    err_ = np.abs(grid_r - deq(qz(grid_r)))
    c.true('D5 Thm 6.42 interval, ties ' + name, np.all(err_[inside] <= S / 2) and np.all(err_[~inside] > S / 2))
# rounding the zero-point shifts the grid by at most S/2 and keeps the bound on [alpha, beta]
ok = True
for _ in range(300):
    al, be = -rng5.uniform(0, 3), rng5.uniform(0.1, 3); Sb = (be - al) / 15; Zb = np.round(-al / Sb)
    ok &= abs(-Sb * Zb - al) <= Sb / 2 + 1e-12
    rs_ = np.linspace(al, be, 101); ok &= np.all(np.abs(rs_ - Sb * (np.clip(np.round(rs_ / Sb) + Zb, 0, 15) - Zb)) <= Sb / 2 + 1e-12)
c.true('D5 rounded zero-point', ok)
# Proposition 6.44 at the start of Example 5: true derivative 0, estimator 1.1
F5 = lambda w: (0.25 * np.round(w / 0.25) - 0.2)**2
c.close('D5 Prop 6.44 true derivative is 0', (F5(0.8 + 1e-6) - F5(0.8 - 1e-6)) / 2e-6, 0.0)
c.close('D5 Prop 6.44 estimator', 2 * (0.25 * np.round(0.8 / 0.25) - 0.2), 1.1)
# common mistakes: subtracting the minimum
with warnings.catch_warnings():
    warnings.simplefilter('ignore')
    c.true('D5 subtracting the minimum of (0,800) overflows', np.isinf(np.exp(np.array([0., 800.]) - 0.0)[1]))
# go further
c.close('D5 GF temperature limit', 0.01 * stable(np.array([0., 2., 3.]) / 0.01)[1], 3.0, 1e-2)
c.true('D5 GF bits for error 0.01 on [-1,1]', 2 / 127 / 2 <= 0.01 < 2 / 63 / 2 and 2 / 63 > 0.02)
# bridge-style check reused later: logits in single precision
c.true('D5 self-test: double threshold', abs(np.log(np.finfo(np.float64).max) - 709.78) < 0.01)

# ==== Day 6 checkpoint and teaching guide ====
import os as d6_os, re as d6_re, sys as d6_sys, subprocess as d6_sub
from _check import same_output
d6_week = d6_os.path.join(d6_os.path.dirname(d6_os.path.abspath(__file__)), '..', '..', 'docs', 'weeks', 'week-06-matrix-calculus-and-computation')
def d6_read(name):
    return open(d6_os.path.join(d6_week, name), encoding='utf8').read()
d6_page = d6_read('day-6-matrix-calculus-and-computation-checkpoint.md')
d6_x, d6_y = sp.symbols('d6_x d6_y')
def d6_ex(label, got, want):
    """c.exact, with plain lists compared as column vectors."""
    c.exact(label, *[M(v_) if isinstance(v_, list) else v_ for v_ in (got, want)])

# Task (a)
d6_A = M([[2, 1], [0, 1]]); d6_v = M([d6_x, d6_y])
d6_q = sp.expand((d6_v.T * d6_A * d6_v)[0])
d6_ex('D6 a expansion', d6_q, 2 * d6_x**2 + d6_x * d6_y + d6_y**2)
d6_ex('D6 a A+A^T', d6_A + d6_A.T, M([[4, 1], [1, 2]]))
d6_ex('D6 a gradient', (d6_A + d6_A.T) * M([1, 2]), M([6, 5]))
d6_ex('D6 a partials', M([sp.diff(d6_q, d6_x), sp.diff(d6_q, d6_y)]), M([4 * d6_x + d6_y, d6_x + 2 * d6_y]))
d6_qf = lambda a, b: d6_q.subs({d6_x: a, d6_y: b})
d6_ex('D6 a large-step values', [d6_qf(R(3, 2), 2), d6_qf(R(1, 2), 2), d6_qf(1, R(5, 2)), d6_qf(1, R(3, 2))],
        [R(23, 2), R(11, 2), R(43, 4), R(23, 4)])
d6_ex('D6 a differences', [d6_qf(R(3, 2), 2) - d6_qf(R(1, 2), 2), d6_qf(1, R(5, 2)) - d6_qf(1, R(3, 2))], [6, 5])
d6_ex('D6 a wrong 2Ax', 2 * d6_A * M([1, 2]), M([8, 4]))
# Task (b)
d6_a, d6_f = 2**2, 2**2 * 3
c.close('D6 b forward', [d6_a, d6_f], [4, 12])
d6_abar, d6_ybar = 3, d6_a
c.close('D6 b adjoints', [d6_abar, d6_ybar, d6_abar * 2 * 2], [3, 4, 12])
d6_ex('D6 b direct', [sp.diff(d6_x**2 * d6_y, d6_x).subs({d6_x: 2, d6_y: 3}), sp.diff(d6_x**2 * d6_y, d6_y).subs({d6_x: 2, d6_y: 3})], [12, 4])
# Task (c)
c.close('D6 c lse', np.logaddexp(1000.0, 1000.0), 1000 + np.log(2))
c.close('D6 c printed value', 1000 + np.log(2), 1000.6931, 1e-7)
with np.errstate(over='ignore'):
    c.true('D6 c e^1000 overflows, threshold 709.78', np.isinf(np.exp(1000.0)) and abs(np.log(np.finfo(float).max) - 709.78) < 0.01)
# Task (d)
d6_S, d6_Z = R(5, 100), 10
d6_t = R(37, 100) / d6_S
d6_ex('D6 d r/S', d6_t, R(37, 5))
d6_qi = int(np.round(float(d6_t))) + d6_Z
c.true('D6 d q = 17, allowed in 8 bits', d6_qi == 17 and 0 <= d6_qi <= 255)
d6_ex('D6 d rhat, error, S/2, S q', [d6_S * (d6_qi - d6_Z), R(37, 100) - d6_S * (d6_qi - d6_Z), d6_S / 2, d6_S * d6_qi], [R(35, 100), R(2, 100), R(25, 1000), R(85, 100)])
# marking scheme: 4 + 8 + 4 + 4
d6_marks = [4, 8, 4, 4]
d6_ex('D6 total marks', sum(d6_marks), 20)
d6_ex('D6 secure thresholds', [int(sp.ceiling(R(3, 4) * m_)) for m_ in d6_marks], [3, 6, 3, 3])
d6_ex('D6 half marks', [R(m_, 2) for m_ in d6_marks], [2, 4, 2, 2])
d6_rows = d6_re.findall(r'^\| \([a-d]\) [^|]*\| (\d+) \| (.*\|)$', d6_page, flags=d6_re.M)
c.true('D6 marking rows: four, with the stated totals', [int(t_) for t_, _ in d6_rows] == d6_marks)
c.true('D6 marking rows add up to the part totals', all(
    sum(int(v_) for v_ in d6_re.findall(r'\((\d)\)(?=,|\s*\|)', row_)) == int(tot_) for tot_, row_ in d6_rows))
# retry problems
d6_A2 = M([[1, 3], [1, 2]])
d6_ex('D6 retry a', (d6_A2 + d6_A2.T) * M([2, 1]), M([8, 12]))
d6_ex('D6 retry b', [sp.diff(d6_x * d6_y**2, d6_x).subs({d6_x: 3, d6_y: 2}), sp.diff(d6_x * d6_y**2, d6_y).subs({d6_x: 3, d6_y: 2})], [4, 12])
c.close('D6 retry c', [np.log(np.sum(np.exp(np.zeros(3)))) + 500, 500 + np.log(3)], [501.0986123, 501.0986123], 1e-9)
c.close('D6 retry c printed', 500 + np.log(3), 501.0986, 1e-7)
d6_r2 = -0.23; d6_q2 = np.round(d6_r2 / 0.05) + 10
c.close('D6 retry d', [d6_r2 / 0.05, d6_q2, 0.05 * (d6_q2 - 10), abs(d6_r2 - 0.05 * (d6_q2 - 10))], [-4.6, 5, -0.25, 0.02])
# bridge problem
d6_X = M([[1, 1], [1, 2], [1, 3]]); d6_t3 = M([1, 2, 2])
d6_loss = lambda w: ((d6_X * w - d6_t3).T * (d6_X * w - d6_t3))[0]
d6_G = 2 * (d6_X * M([0, 0]) - d6_t3)
d6_ex('D6 bridge L(0)', d6_loss(M([0, 0])), 9)
d6_ex('D6 bridge G and gradient at 0', d6_G.col_join(d6_X.T * d6_G), M([-2, -4, -4, -10, -22]))
d6_ex('D6 bridge Week 5 formula', -2 * d6_X.T * d6_t3, M([-10, -22]))
d6_ex('D6 bridge X^T X', d6_X.T * d6_X, M([[3, 6], [6, 14]])); d6_ex('D6 bridge X^T y', d6_X.T * d6_t3, M([5, 11]))
d6_w = (d6_X.T * d6_X).LUsolve(d6_X.T * d6_t3)
d6_res = d6_X * d6_w - d6_t3
d6_ex('D6 bridge wstar', d6_w, M([R(2, 3), R(1, 2)]))
d6_ex('D6 bridge residual', d6_res, M([R(1, 6), -R(1, 3), R(1, 6)]))
d6_ex('D6 bridge perpendicular', d6_X.T * d6_res, M([0, 0]))
d6_ex('D6 bridge minimum', d6_loss(d6_w), R(1, 6))
d6_what = M([int(np.round(float(v_ / R(1, 4)))) * R(1, 4) for v_ in d6_w])
d6_ex('D6 bridge w/S', d6_w / R(1, 4), M([R(8, 3), 2])); d6_ex('D6 bridge stored weights', d6_what, M([R(3, 4), R(1, 2)]))
d6_dw = d6_what - d6_w
d6_ex('D6 bridge delta', d6_dw, M([R(1, 12), 0]))
c.true('D6 bridge delta within S/2', max(abs(v_) for v_ in d6_dw) <= R(1, 8))
d6_ex('D6 bridge X delta', d6_X * d6_dw, M([1, 1, 1]) / 12)
d6_ex('D6 bridge rise and new loss', [(d6_X * d6_dw).dot(d6_X * d6_dw), d6_loss(d6_what), d6_loss(d6_what) - d6_loss(d6_w)], [R(1, 48), R(3, 16), R(1, 48)])
c.close('D6 bridge 3/16', float(R(3, 16)), 0.1875)
d6_Xn = np.array(d6_X.tolist(), float); d6_z = d6_Xn @ np.array([0.0, 400.0])
c.close('D6 bridge z', d6_z, [400, 800, 1200])
with np.errstate(all='ignore'):
    d6_e = np.exp(d6_z); d6_naive = d6_e / d6_e.sum()
c.true('D6 bridge e^400 finite, others overflow', np.isfinite(d6_e[0]) and np.isinf(d6_e[1:]).all())
c.true('D6 bridge naive softmax is (0, nan, nan)', d6_naive[0] == 0 and np.isnan(d6_naive[1:]).all())
d6_sh = np.exp(d6_z - d6_z.max()); d6_p = d6_sh / d6_sh.sum()
c.true('D6 bridge underflow and rounding', d6_sh[0] == 0 and d6_sh.sum() == 1.0 and abs(d6_sh[1] - 1.9e-174) < 0.05e-174 and d6_sh[1] < 2.0**-53)
c.close('D6 bridge stable softmax and lse', [d6_p[0], d6_p[2], d6_z.max() + np.log(d6_sh.sum())], [0, 1, 1200])
c.true('D6 bridge spacing near 1200 is 2^-42', np.spacing(1200.0) == 2.0**-42 and abs(2.0**-42 - 2.3e-13) < 0.05e-13)
c.close('D6 bridge gradient of lse(Xw)', d6_Xn.T @ d6_p, [1, 3])
# cumulative review
c.close('D6 R1', [np.log(4), 1 / (1 + np.exp(-np.log(4)))], [1.386294361, 0.8])
c.close('D6 R1 printed', np.log(4), 1.3863, 1e-4)
d6_ex('D6 R2 counts', [100 * 50 * 20 + 100 * 20, 50 * 20 + 100 * 50, sp.Integer(102000) / 6000], [102000, 6000, 17])
d6_Gm = M([[1, 2], [2, 4], [3, 6]])
c.true('D6 R3 rank, null space, outer product', d6_Gm.rank() == 1 and d6_Gm * M([-2, 1]) == sp.zeros(3, 1) and M([1, 2, 3]) * M([[1, 2]]) == d6_Gm)
d6_ex('D6 R4 mean and residual', [R(1 + 2 + 6, 3), sum([1 - 3, 2 - 3, 6 - 3])], [3, 0])
c.close('D6 R5 bound, estimate, error', [np.exp(0.5) * 0.5**3 / 6, 1 + 0.5 + 0.5**2 / 2, np.exp(0.5) - 1.625], [0.0343, 1.625, 0.0237], 2e-3)
c.true('D6 R5 error inside the bound', np.exp(0.5) - 1.625 <= np.exp(0.5) * 0.5**3 / 6)
d6_tt = np.exp(-40.0)
c.true('D6 R6 rounding', np.log(1 + d6_tt) == 0.0 and abs(d6_tt - 4.25e-18) < 0.01e-18 and abs(2.0**-53 - 1.11e-16) < 0.01e-16 and d6_tt < 2.0**-53)
d6_ex('D6 R7 eigenvalues', sorted(sp.hessian(d6_x**2 + 4 * d6_x * d6_y + d6_y**2, (d6_x, d6_y)).eigenvals()), [-2, 6])
d6_ex('D6 R7 Hessian is A+A^T', M([[1, 2], [2, 1]]) + M([[1, 2], [2, 1]]).T, M([[2, 4], [4, 2]]))

# teaching guide: prerequisite check
d6_f1 = d6_x**2 * d6_y + d6_y**3
d6_ex('TG q1', [sp.diff(d6_f1, d6_x).subs({d6_x: 1, d6_y: 2}), sp.diff(d6_f1, d6_y).subs({d6_x: 1, d6_y: 2})], [4, 13])
d6_ex('TG q2', M([d6_x * d6_y, d6_x + d6_y]).jacobian([d6_x, d6_y]).subs({d6_x: 2, d6_y: 3}), M([[3, 2], [1, 1]]))
c.true('TG q3', (np.ones((3, 4)) @ np.ones((4, 2))).shape == (3, 2) and 3 * 4 * 2 == 24)
d6_ex('TG q4', -2 * M([[1, 0], [0, 1], [1, 1]]).T * M([1, 2, 3]), M([-8, -10]))
c.true('TG q5', 1.0 + 1e-20 == 1.0)
# teaching guide: exit tickets and oral questions
d6_N = M([[0, 1], [0, 0]])
d6_ex('TG exit 1', (d6_N + d6_N.T) * M([2, 3]), M([3, 2]))
d6_ex('TG exit 2', M([1, 1]) * M([[2, 0]]), M([[2, 0], [2, 0]]))
d6_ex('TG exit 3', [2 * (1 + 2), sp.diff((d6_x + d6_y)**2, d6_x).subs({d6_x: 1, d6_y: 2}), sp.diff((d6_x + d6_y)**2, d6_y).subs({d6_x: 1, d6_y: 2})], [6, 6, 6])
d6_ex('TG exit 4 multiplications', 2 * 8 * 3 * 2, 96)
c.close('TG exit 5', 100 + np.log(3), 101.0986, 1e-6)
c.true('TG oral 7 and 8', 1000 > np.log(np.finfo(float).max) and 0.4 > 0.5 / 2)

# ==== Reference sheet and computational lab ====
# thresholds quoted on the reference sheet
c.close('REF overflow thresholds', [np.log(np.finfo(np.float64).max), np.log(float(np.finfo(np.float32).max)), np.log(65504.0)], [709.78, 88.72, 11.09], 1e-4)
ref_text = d6_read('reference.md')
ref_nums = [int(n_) for n_ in d6_re.findall(r'^- \*\*(?:Definition|Theorem|Proposition|Lemma|Corollary) 6\.(\d+)', ref_text, flags=d6_re.M)]
c.true('REF lists each numbered item 6.1 to 6.44 once', sorted(ref_nums) == list(range(1, 45)))
ref_days = ''.join(d6_read(f_) for f_ in sorted(d6_os.listdir(d6_week)) if d6_re.match(r'day-[1-5]-', f_))
c.true('REF names and kinds match the day pages', sorted(d6_re.findall(r'^- \*\*((?:Definition|Theorem|Proposition|Lemma|Corollary) 6\.\d+ \(.*?\))\*\*', ref_text, flags=d6_re.M))
       == sorted(s_ for s_ in d6_re.findall(r'^> \*\*((?:Definition|Theorem|Proposition|Lemma|Corollary) 6\.\d+ \(.*?\))\.\*\*', ref_days, flags=d6_re.M)))

# lab.md: run every lab and compare its output with the Expected output block
lab_text = d6_read('lab.md')
lab_codes = d6_re.findall(r'```python\n(.*?)```', lab_text, flags=d6_re.S)
lab_wants = d6_re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', lab_text, flags=d6_re.S)
c.true('LAB six labs with code and expected output', len(lab_codes) == 6 and len(lab_wants) == 6)
lab_outs = []
for lab_k, (lab_code, lab_want) in enumerate(zip(lab_codes, lab_wants), 1):
    lab_got = d6_sub.run([d6_sys.executable, '-c', lab_code], capture_output=True, text=True, timeout=60, cwd='/tmp').stdout
    lab_outs.append(lab_got)
    c.true('LAB %d output matches the Expected output block' % lab_k, same_output(lab_got, lab_want)[0])
# claims made in the interpretations
c.true('LAB1 verdicts', lab_outs[0].count('(A+A^T)x confirmed: True   2Ax confirmed: False') == 2)
lab_e = [float(v_) for v_ in d6_re.findall(r'error = (\S+)', lab_outs[0])]
c.close('LAB1 error falls by 100', lab_e[0] / lab_e[1], 100, 1e-2)
c.true('LAB2 ranks and verdicts', 'one example: 1' in lab_outs[1] and 'batch gradient: 3' in lab_outs[1] and 'confirmed: False' in lab_outs[1])
lab_rem = d6_re.findall(r'remainder / t\^2 = (\S+)', lab_outs[1]) + d6_re.findall(r'\|\|dW x\|\|\^2 = (\S+)', lab_outs[1])
c.true('LAB2 remainder over t^2 equals ||dW x||^2', len(lab_rem) == 3 and len(set(lab_rem)) == 1)
d6_ex('LAB3 costs', [3 * 200**2, 2 * 200**3 + 200**2], [120000, 16040000])
lab_x, lab_y = sp.symbols('lab_x lab_y')
lab_f = (lab_x * lab_y + sp.exp(-lab_x * lab_y)) * lab_y
lab_at = {lab_x: R(3, 2), lab_y: R(4, 5)}
c.close('LAB3 value and derivatives', [float(lab_f.subs(lab_at)), float(sp.diff(lab_f, lab_x).subs(lab_at)), float(sp.diff(lab_f, lab_y).subs(lab_at))],
        [1.2010, 0.4472, 2.3398], 1e-4)
d6_ex('LAB4 counts', [20 * 3 * 2, 2 * 20 * 3 * 2], [120, 240])
c.true('LAB4 verdicts', lab_outs[3].count('True') == 5 and 'in place of the sum: False' in lab_outs[3])
c.true('LAB5 naive failures', 'in double True, in single True' in lab_outs[4] and 'in double True, in single False' in lab_outs[4]
       and 'in double False, in single False' in lab_outs[4])
c.true('LAB5 lse - t does not depend on t', lab_outs[4].count('lse - t = 0.407606') == 3)
c.close('LAB5 value of lse - t', np.log(np.exp(-2) + 1 + np.exp(-1)), 0.407606, 1e-6)
c.true('LAB6 within the bound and tight', lab_outs[5].count('within S/2: True   largest error / (S/2) = 1.000') == 3)
c.close('LAB6 clipped value', 1.0 / (3.0 / 255 / 2), 170)
c.true('LAB6 cycle of five values', 'steps 24 to 33: 0.16 0.15 0.14 0.13 0.12 0.16 0.15 0.14 0.13 0.12' in lab_outs[5]
       and sum(0.25 * np.round(v_ / 0.25) == 0.25 for v_ in (0.16, 0.15, 0.14, 0.13, 0.12)) == 4)

c.done()
