"""Verification for Week 11 (Optimization).

Every number stated in the lesson pages, the checkpoint, the guide, the reference sheet and the lab is
recomputed here. The numbered results are also spot-checked on examples.
"""
import itertools
import os
import re
import subprocess
import sys

import numpy as np
import sympy as sp

from _check import Checker, same_output

c = Checker(11)
R = sp.Rational
x, y = sp.symbols('x y')


def grad2(f):
    return sp.Matrix([sp.diff(f, x), sp.diff(f, y)])


def steps_to_reduce(H, x0, eta, factor):
    z = np.array(x0, float); n0 = np.linalg.norm(z); k = 0
    while np.linalg.norm(z) > n0 / factor:
        z = z - eta * H @ z; k += 1
    return k


def momentum(grads, beta, eta, th0):
    v, th, out = 0.0, th0, []
    for g in grads:
        v = beta * v + g; th = th - eta * v; out.append((v, th))
    return out


def momentum_quad(lam, beta, eta, th0, n):
    v, th, out = 0.0, th0, [th0]
    for _ in range(n):
        v = beta * v + lam * th; th = th - eta * v; out.append(th)
    return out


def adam_steps(grads, b1=0.9, b2=0.999, eta=0.1):
    m = v = 0.0; out = []
    for t, g in enumerate(grads, 1):
        m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g
        mh, vh = m / (1 - b1**t), v / (1 - b2**t)
        out.append((m, v, mh, vh, -eta * mh / np.sqrt(vh)))
    return out


def modulus(beta, s):
    """Moduli of the roots of r^2 - (1 + beta - s) r + beta."""
    return np.abs(np.roots([1, -(1 + beta - s), beta]))


# =================================================================== Plan-block Check lines, Days 1 to 3
f = x**2 + 2 * y**2
c.exact('plan D1a gradient', grad2(f), sp.Matrix([2 * x, 4 * y]))
p1 = sp.Matrix([1, 1]) - R(1, 4) * grad2(f).subs({x: 1, y: 1})
c.exact('plan D1a new point', p1, sp.Matrix([R(1, 2), 0]))
c.exact('plan D1a values', sp.Matrix([f.subs({x: 1, y: 1}), f.subs({x: p1[0], y: p1[1]})]), sp.Matrix([3, R(1, 4)]))
c.close('plan D1b factors at 1/3', np.abs(1 - np.array([2, 4]) / 3), [1 / 3, 1 / 3])
c.close('plan D1c ratio', np.log(1000) / np.log(101 / 99), 345.38, 1e-4)
c.true('plan D1c: 345 steps are just short, 346 reach 1000', (99 / 101)**345 > 1e-3 > (99 / 101)**346)
r = momentum([2, 1], 0.5, 0.1, 1.0); c.close('plan D2a', [r[0], r[1]], [(2, 0.8), (2, 0.6)])
c.close('plan D2b', momentum_quad(1, 0.5, 0.5, 1.0, 3), [1, 0.5, 0, -0.25])
g3 = np.array([1 * (1 - 1), 2 * (2 - 0)])
c.close('plan D3a', [g3[0], g3[1], g3.mean(), g3.var(), 1 - 0.1 * g3.mean(), 1 - 0.1 * g3[1]], [0, 4, 2, 4, 0.8, 0.6])
c.close('plan D3b', adam_steps([2])[0], [0.2, 0.004, 2, 4, -0.1])
c.close('plan D3b scaled', adam_steps([20])[0][4], -0.1)

# =================================================================== Day 1
# Section 2: the saddle x^2 - y^2
c.exact('D1 saddle x^2-y^2 at (0,y)', (x**2 - y**2).subs({x: 0}), -y**2)

# Proposition 11.5 identity on a random symmetric positive definite H
rng = np.random.default_rng(11)
B = rng.normal(size=(3, 3)); H3 = B.T @ B + np.eye(3); b3 = rng.normal(size=3)
q = lambda z: 0.5 * z @ H3 @ z - b3 @ z + 2.0
xs3 = np.linalg.solve(H3, b3); z3 = rng.normal(size=3)
c.close('Prop 11.5 identity', q(z3) - q(xs3), 0.5 * (z3 - xs3) @ H3 @ (z3 - xs3))
# Theorem 11.6(ii)
lam3, Q3 = np.linalg.eigh(H3); eta3 = 0.9 / lam3.max(); e = z3 - xs3; co = Q3.T @ e
for _ in range(7):
    z3 = z3 - eta3 * (H3 @ z3 - b3)
c.close('Thm 11.6 expansion', z3 - xs3, Q3 @ (co * (1 - eta3 * lam3)**7))
c.close('Thm 11.6 length', np.sum((z3 - xs3)**2), np.sum(co**2 * (1 - eta3 * lam3)**14))
# Theorem 11.9: eta* minimises the contraction factor on a fine grid
for m, L in [(1, 9), (2, 8), (1, 1), (0.5, 20)]:
    etas = np.linspace(0, 2.5 / L, 20001)
    rho = np.maximum(np.abs(1 - etas * m), np.abs(1 - etas * L))
    c.close('Thm 11.9 minimiser m=%g L=%g' % (m, L), etas[rho.argmin()], 2 / (m + L), 2e-4)
    c.close('Thm 11.9 minimum m=%g L=%g' % (m, L), max(abs(1 - 2 * m / (m + L)), abs(1 - 2 * L / (m + L))), (L - m) / (L + m))
c.close('D1 large-kappa approximation of ln(1/rho)', np.log(1001 / 999), 2 / 1000, 1e-5)

# Worked example 1
H = sp.Matrix([[2, 1], [1, 2]]); b = sp.Matrix([3, 0])
xs = H.inv() * b
c.exact('D1 ex1 minimiser', xs, sp.Matrix([2, -1]))
c.exact('D1 ex1 inverse', H.inv(), sp.Matrix([[2, -1], [-1, 2]]) / 3)
c.true('D1 ex1 eigenvalues 1 and 3', sorted(H.eigenvals()) == [1, 3])
c.exact('D1 ex1 trace and det', sp.Matrix([H.trace(), H.det()]), sp.Matrix([4, 3]))
c.exact('D1 ex1 eigenvector (1,-1) for 1', H * sp.Matrix([1, -1]) - sp.Matrix([1, -1]), sp.zeros(2, 1))
c.exact('D1 ex1 eigenvector (1,1) for 3', H * sp.Matrix([1, 1]) - 3 * sp.Matrix([1, 1]), sp.zeros(2, 1))
f1 = x**2 + x * y + y**2 - 3 * x
c.exact('D1 ex1 gradient', grad2(f1), sp.Matrix([2 * x + y - 3, x + 2 * y]))
c.exact('D1 ex1 f at minimiser', f1.subs({x: 2, y: -1}), -3)
eta = R(1, 2); M = sp.eye(2) - eta * H
c.exact('D1 ex1 M', M, sp.Matrix([[0, -R(1, 2)], [-R(1, 2), 0]]))
c.true('D1 ex1 M eigenvalues', sorted(M.eigenvals()) == [-R(1, 2), R(1, 2)])
e0 = -xs; c.exact('D1 ex1 e0', e0, sp.Matrix([-2, 1]))
e1 = M * e0; c.exact('D1 ex1 e1', e1, sp.Matrix([-R(1, 2), 1]))
x1 = -eta * (-b)
c.exact('D1 ex1 x1 direct', x1, sp.Matrix([R(3, 2), 0])); c.exact('D1 ex1 x1 via error', xs + e1, x1)
c.exact('D1 ex1 f(x1), f(x0)', sp.Matrix([f1.subs({x: R(3, 2), y: 0}), f1.subs({x: 0, y: 0})]), sp.Matrix([-R(9, 4), 0]))
for k, ek in enumerate([e0, e1, M * e1]):
    c.exact('D1 ex1 |e_%d|^2' % k, (ek.T * ek)[0], R(5, 4**k))
# Worked example 2
H2 = np.diag([1.0, 9.0]); lam = np.array([1.0, 9.0])
c.close('D1 ex2 limit 2/9', 2 / 9, 0.222, 2e-3)
c.close('D1 ex2 best eta', 2 / lam.sum(), 0.2)
c.close('D1 ex2 factors', 1 - 0.2 * lam, [0.8, -0.8])
c.close('D1 ex2 kappa rate', (9 - 1) / (9 + 1), 0.8)
c.close('D1 ex2 steps formula', np.log(100) / np.log(1.25), 20.6377, 1e-4)
c.true('D1 ex2 0.8^20 > 0.01 > 0.8^21', 0.8**20 > 0.01 > 0.8**21)
c.close('D1 ex2 0.8^20', 0.8**20, 0.0115, 1e-2)
c.true('D1 ex2 simulated 21 steps at eta 0.2', steps_to_reduce(H2, [4, 1], 0.2, 100) == 21)
c.close('D1 ex2 eta .05 factors', 1 - 0.05 * lam, [0.95, 0.55])
c.true('D1 ex2 formula 90 steps at eta .05', int(np.ceil(np.log(100) / np.log(1 / 0.95))) == 90)
c.true('D1 ex2 simulated 90 steps at eta .05', steps_to_reduce(H2, [4, 1], 0.05, 100) == 90)
c.close('D1 ex2 eta .23 factor', 1 - 9 * 0.23, -1.07)
# Day 1 python block
Hn = np.array([[2.0, 1.0], [1.0, 2.0]]); bn = np.array([3.0, 0.0]); xst = np.linalg.solve(Hn, bn); xn = np.zeros(2)
c.close('D1 block eigenvalues', np.linalg.eigvalsh(np.eye(2) - 0.5 * Hn), [-0.5, 0.5])
for k in range(1, 5):
    xn = xn - 0.5 * (Hn @ xn - bn)
    c.close('D1 block ratio k=%d' % k, np.linalg.norm(xn - xst) * 2**k / np.sqrt(5), 1.0)
# Practice A1
fA = 3 * x**2 + y**2 - 6 * x + 2 * y + 7
gA = grad2(fA)
c.exact('D1 A1 gradient', gA, sp.Matrix([6 * x - 6, 2 * y + 2]))
c.exact('D1 A1 minimiser', sp.Matrix([sp.solve(gA[0], x)[0], sp.solve(gA[1], y)[0]]), sp.Matrix([1, -1]))
c.exact('D1 A1 f min and f(0,0)', sp.Matrix([fA.subs({x: 1, y: -1}), fA.subs({x: 0, y: 0})]), sp.Matrix([3, 7]))
xA = -R(1, 8) * gA.subs({x: 0, y: 0})
c.exact('D1 A1 step', xA, sp.Matrix([R(3, 4), -R(1, 4)])); c.exact('D1 A1 f after', fA.subs({x: xA[0], y: xA[1]}), R(15, 4))
# Practice A2
c.close('D1 A2 best eta', 2 / 10, 0.2)
c.close('D1 A2 factors', 1 - 0.2 * np.array([2, 8]), [0.6, -0.6]); c.close('D1 A2 rate', (4 - 1) / (4 + 1), 0.6)
c.close('D1 A2 steps formula', np.log(100) / np.log(5 / 3), 9.02, 1e-3)
c.true('D1 A2 0.6^9 > 0.01 > 0.6^10', 0.6**9 > 0.01 > 0.6**10)
c.close('D1 A2 0.6^9, 0.6^10', [0.6**9, 0.6**10], [0.0101, 0.0060], 1e-2)
# Practice B1
HB = sp.Matrix([[4, 1], [1, 4]]); bB = sp.Matrix([5, 10]); xB = HB.inv() * bB
c.exact('D1 B1 inverse', HB.inv(), sp.Matrix([[4, -1], [-1, 4]]) / 15)
c.exact('D1 B1 x*', xB, sp.Matrix([R(2, 3), R(7, 3)])); c.true('D1 B1 eigenvalues', sorted(HB.eigenvals()) == [3, 5])
x1B = -R(1, 5) * (-bB); c.exact('D1 B1 x1 direct', x1B, sp.Matrix([1, 2]))
MB = sp.eye(2) - R(1, 5) * HB; e1B = MB * (-xB)
c.exact('D1 B1 M', MB, sp.Matrix([[1, -1], [-1, 1]]) / 5)
c.exact('D1 B1 e1', e1B, sp.Matrix([R(1, 3), -R(1, 3)])); c.exact('D1 B1 x1 via error', xB + e1B, x1B)
# Practice C1
u = sp.Symbol('u')
c.exact('D1 C1 f in u', (R(1, 2) * (x**2 + 16 * y**2)).subs(y, u / 4), R(1, 2) * (x**2 + u**2))
c.exact('D1 C1 rate', R(16 - 1, 16 + 1), R(15, 17))
c.close('D1 C1 steps formula', np.log(100) / np.log(17 / 15), 36.8, 1e-3)
c.true('D1 C1 37 steps', int(np.ceil(np.log(100) / np.log(17 / 15))) == 37)
# Practice D1
c.close('D1 D1 limit', 2 / 10, 0.2); c.close('D1 D1 eta .5 factors', 1 - 0.5 * np.array([2, 10]), [0, -4])
# Practice E1
HE = sp.Matrix([[2, 4], [4, 6]])
c.exact('D1 E1 trace and det', sp.Matrix([HE.trace(), HE.det()]), sp.Matrix([8, -4]))
c.true('D1 E1 eigenvalues', sorted(HE.eigenvals(), key=float) == [4 - 2 * sp.sqrt(5), 4 + 2 * sp.sqrt(5)])
c.close('D1 E1 eig numeric', [4 - 2 * np.sqrt(5), 4 + 2 * np.sqrt(5)], [-0.47, 8.47], 2e-2)
fE = x**2 + 4 * x * y + 3 * y**2
c.exact('D1 E1 gradient', grad2(fE), sp.Matrix([2 * x + 4 * y, 4 * x + 6 * y]))
c.exact('D1 E1 values', sp.Matrix([fE.subs({x: 1, y: 0}), fE.subs({x: 3, y: -2})]), sp.Matrix([1, -3]))
# Self-test and Go further
c.close('D1 self-test 2', [2 / 4, 2 / 5, (4 - 1) / (4 + 1)], [0.5, 0.4, 0.6])
c.exact('D1 GF rate at eta=1/L, kappa 9', 1 - R(1, 9), R(8, 9))

# =================================================================== Day 2
# Worked example 1 and Proposition 11.12
r = momentum([1, 2, -1], 0.9, 0.2, 3)
c.close('D2 ex1 v', [r[0][0], r[1][0], r[2][0]], [1, 2.9, 1.61])
c.close('D2 ex1 theta', [r[0][1], r[1][1], r[2][1]], [2.8, 2.22, 1.898])
c.close('D2 ex1 table steps', [0.2 * 2.9, 0.2 * 1.61, 0.9 * 2.9], [0.58, 0.322, 2.61])
c.close('D2 ex1 unrolled v3', -1 + 0.9 * 2 + 0.81 * 1, 1.61)
c.close('D2 steady limit 10', 1 / (1 - 0.9), 10)
for beta in (0.3, 0.9):
    v = 0.0
    for t in range(1, 8):
        v = beta * v + (-1)**(t + 1)
        c.close('Prop 11.12 alternating beta=%g t=%d' % (beta, t), v, (-1)**(t + 1) * (1 - (-beta)**t) / (1 + beta))
# Proposition 11.13 on a random quadratic
beta, et = 0.5, 0.8 / lam3.max(); th = rng.normal(size=3); v = np.zeros(3); qv = Q3[:, 2]
errs = [qv @ (th - xs3)]
for _ in range(6):
    v = beta * v + H3 @ th - b3; th = th - et * v; errs.append(qv @ (th - xs3))
a = 1 + beta - et * lam3[2]
c.close('Prop 11.13 first step', errs[1], (1 - et * lam3[2]) * errs[0])
c.close('Prop 11.13 recurrence', errs[2:], [a * errs[t - 1] - beta * errs[t - 2] for t in range(2, 7)])
# Theorem 11.14 on a grid
for beta in (0.0, 0.25, 0.36, 0.81):
    lo, hi = (1 - np.sqrt(beta))**2, (1 + np.sqrt(beta))**2
    for s in np.linspace(0.013, 4.1, 180):
        md = modulus(beta, s)
        if abs(s - 2 * (1 + beta)) > 1e-6:
            c.true('Thm 11.14(i) beta=%g s=%g' % (beta, s), (md.max() < 1) == (s < 2 * (1 + beta)))
        if beta and lo < s < hi:
            c.close('Thm 11.14(ii) beta=%g s=%g' % (beta, s), md, [np.sqrt(beta)] * 2, 1e-7)
        elif s < lo - 1e-9 or s > hi + 1e-9:
            c.true('Thm 11.14(iii) beta=%g s=%g' % (beta, s), md.max() > np.sqrt(beta))
# Worked example 2
th = momentum_quad(4, 0.6, 0.15, 2.0, 5)
c.close('D2 ex2 theta', th, [2, 0.8, -0.4, -0.88, -0.64, -0.112])
c.close('D2 ex2 a and disc', [1 + 0.6 - 0.6, 1**2 - 4 * 0.6], [1, -1.4])
c.close('D2 ex2 recurrence theta2', 0.8 - 0.6 * 2, -0.4)
c.true('D2 ex2 inside window', (1 - np.sqrt(0.6))**2 < 0.6 < (1 + np.sqrt(0.6))**2)
c.close('D2 ex2 root modulus', modulus(0.6, 0.6), [np.sqrt(0.6)] * 2)
c.close('D2 ex2 sqrt 0.6', np.sqrt(0.6), 0.775, 1e-3)
c.true('D2 ex2 plain factor 0.4 is faster', abs(1 - 0.6) < np.sqrt(0.6))
# Theorem 11.15 and worked example 3
for mu, L in [(1, 4), (1, 16), (0.5, 50), (3, 3)]:
    sb = (np.sqrt(L / mu) - 1) / (np.sqrt(L / mu) + 1); et = 4 / (np.sqrt(L) + np.sqrt(mu))**2
    c.close('Thm 11.15 window ends mu=%g L=%g' % (mu, L), [et * mu, et * L], [(1 - sb)**2, (1 + sb)**2])
    for s in np.linspace(et * mu, et * L, 7):
        c.close('Thm 11.15 modulus mu=%g L=%g s=%g' % (mu, L, s), modulus(sb**2, s), [sb, sb], 1e-6)
sb = (np.sqrt(16) - 1) / (np.sqrt(16) + 1); beta = sb**2; eta = 4 / (4 + 1)**2
c.close('D2 ex3 sqrt beta, beta, eta', [sb, beta, eta], [0.6, 0.36, 0.16])
c.close('D2 ex3 window ends', [eta, 16 * eta], [(1 - 0.6)**2, (1 + 0.6)**2])
c.close('D2 ex3 gd rate', 15 / 17, 0.88, 3e-3)
Hh = np.diag([1.0, 16.0]); x0 = np.array([12.0, 1.0])


def norms(beta, eta, n):
    z, v = x0.copy(), np.zeros(2); out = [np.linalg.norm(z)]
    for _ in range(n):
        v = beta * v + Hh @ z; z = z - eta * v; out.append(np.linalg.norm(z))
    return np.array(out)


mn, gn = norms(0.36, 0.16, 300), norms(0.0, 2 / 17, 300)
c.true('D2 ex3 momentum 23 steps', np.argmax(mn <= mn[0] * 1e-4) == 23 and np.all(mn[23:] <= mn[0] * 1e-4))
c.true('D2 ex3 gd 74 steps', np.argmax(gn <= gn[0] * 1e-4) == 74)
c.close('D2 block start norm', mn[0], 12.04, 1e-3)
c.close('D2 block printed norms', [gn[24], mn[24]], [0.6, 6e-4], 6e-2)
# Practice A1, A2
r = momentum([3, 1], 0.6, 0.2, 2); c.close('D2 A1', [r[0][0], r[0][1], r[1][0], r[1][1]], [3, 1.4, 2.8, 0.84])
vv, out = 0, []
for _ in range(4):
    vv = 0.8 * vv + 1; out.append(vv)
c.close('D2 A2 v', out, [1, 1.8, 2.44, 2.952]); c.close('D2 A2 limit', 1 / (1 - 0.8), 5)
# Practice B1
c.close('D2 B1 theta', momentum_quad(2, 0.4, 0.3, 1.0, 4), [1, 0.4, -0.08, -0.224, -0.1472])
v = 0.0; thb = 1.0; vs = []
for _ in range(4):
    v = 0.4 * v + 2 * thb; thb = thb - 0.3 * v; vs.append(v)
c.close('D2 B1 velocities', vs, [2, 1.6, 0.48, -0.256])
c.close('D2 B1 a', 1.4 - 0.6, 0.8); c.close('D2 B1 recurrence', [0.8 * 0.4 - 0.4, 0.8 * (-0.08) - 0.4 * 0.4], [-0.08, -0.224])
c.close('D2 B1 disc and modulus', [0.64 - 1.6, np.sqrt(0.4)], [-0.96, 0.632], 1e-3)
# Practice C1
sb = (3 - 1) / (3 + 1); c.close('D2 C1 beta eta', [sb**2, 4 / (3 + 1)**2], [0.25, 0.25])
c.close('D2 C1 a values', [1.25 - 0.25, 1.25 - 0.25 * 9], [1, -1])
c.close('D2 C1 roots', [np.roots([1, -1, 0.25]), np.roots([1, 1, 0.25])], [[0.5, 0.5], [-0.5, -0.5]], 1e-6)
c.close('D2 C1 plain rate', (9 - 1) / (9 + 1), 0.8)
# Practice D1, E1
c.close('D2 D1', [0.6 * 0 + 3, 2 - 0.2 * 3], [3, 1.4]); c.close('D2 D1 student', [0.6 * 2 + 3, 2 - 0.2 * 4.2], [4.2, 1.16])
cc, dd = sp.symbols('cc dd'); sol = sp.solve([cc - R(9, 10) * dd - 1, dd - R(9, 10) * cc + 1], [cc, dd])
c.exact('D2 E1 cycle', sp.Matrix([sol[cc], sol[dd]]), sp.Matrix([R(10, 19), -R(10, 19)]))
c.close('D2 E1 size', 0.1 / 0.19, 1 / (1 + 0.9)); c.close('D2 E1 value', 10 / 19, 0.526, 1e-3)
# Go further: 2x2 step matrix and no sign change below the window
b_, l_, e_, r_ = sp.symbols('beta lambda eta r')
S = sp.Matrix([[b_, l_], [-e_ * b_, 1 - e_ * l_]])
c.exact('D2 GF characteristic polynomial', (r_ * sp.eye(2) - S).det(), r_**2 - (1 + b_ - e_ * l_) * r_ + b_)
for beta in (0.1, 0.36, 0.81):
    s = 0.9 * (1 - np.sqrt(beta))**2
    c.true('D2 GF no sign change beta=%g' % beta, min(momentum_quad(1, beta, s, 1.0, 100)) > 0)

# =================================================================== Day 3
# Worked example 1 and Theorem 11.19
xd = np.array([1, 2, 3]); yd = np.array([2, 1, 0]); wd = 2
g = xd * (wd * xd - yd)
c.close('D3 ex1 sample gradients', g, [0, 6, 18]); c.close('D3 ex1 mean and variance', [g.mean(), g.var()], [8, 56])
c.close('D3 ex1 deviations', g - 8, [-8, -2, 10])
c.close('D3 ex1 updates', [wd - 0.05 * g.mean(), wd - 0.05 * g[2], wd - 0.05 * g[0]], [1.6, 1.1, 2.0])
c.close('D3 ex1 mean of single updates', np.mean([wd - 0.05 * gi for gi in g]), 1.6)
c.true('D3 ex1 no single update equals the full one', all(abs(wd - 0.05 * gi - 1.6) > 1e-9 for gi in g))
pm = [g[list(p)].mean() for p in itertools.combinations(range(3), 2)]
c.close('D3 ex1 pair means', pm, [3, 9, 12]); c.close('D3 ex1 pair average', np.mean(pm), 8)
c.close('D3 ex1 pair variance', [np.var(pm), 56 / 2 * (3 - 2) / (3 - 1)], [14, 14])
pr = [(g[i] + g[j]) / 2 for i in range(3) for j in range(3)]
c.close('D3 ex1 with replacement', [len(pr), np.mean(pr), np.var(pr)], [9, 8, 28])
data = rng.normal(size=(5, 2)); s2v = np.sum((data - data.mean(0))**2) / 5
for Bsz in (1, 2, 3, 5):
    for name, draws, want in [('with', itertools.product(range(5), repeat=Bsz), s2v / Bsz),
                              ('without', itertools.permutations(range(5), Bsz), s2v / Bsz * (5 - Bsz) / 4)]:
        means = np.array([data[list(d)].mean(0) for d in draws])
        c.close('Thm 11.19 %s replacement B=%d mean' % (name, Bsz), means.mean(0), data.mean(0))
        c.close('Thm 11.19 %s replacement B=%d variance' % (name, Bsz), np.sum((means - data.mean(0))**2, 1).mean(), want)
# Theorem 11.20 and worked example 2
an = np.array([1, 2, 6.]); s2 = an.var(); eta = 0.2
c.close('D3 ex2 mean and variance', [an.mean(), s2], [3, 14 / 3])
c.close('D3 ex2 floor B=1, B=2', [eta * s2 / (2 - eta), eta * s2 / (2 * (2 - eta))], [14 / 27, 7 / 27])
c.close('D3 ex2 floor decimals', [14 / 27, 7 / 27], [0.519, 0.259], 2e-3)
c.close('D3 ex2 floor eta .1', 0.1 * s2 / 1.9, 0.246, 2e-3)
c.close('D3 ex2 gap factors', [(1 - 0.1)**2, (1 - 0.2)**2], [0.81, 0.64])
V1 = 0.64 * 9 + 0.04 * 14 / 3; c.close('D3 ex2 one step', V1, 5.95, 1e-3)
c.close('D3 ex2 exact E[e1^2]', np.mean([(0.8 * (-3) + 0.2 * (ai - 3))**2 for ai in an]), V1)
for Bsz in (1, 2):
    states = [-3.0]                               # e_0 for w_0 = 0, then every path of batches
    for k in range(1, 4):
        states = [(1 - eta) * e_k + eta * (np.mean(an[list(d)]) - 3)
                  for e_k in states for d in itertools.product(range(3), repeat=Bsz)]
        F = eta * s2 / (Bsz * (2 - eta))
        c.close('Thm 11.20 closed form B=%d k=%d' % (Bsz, k), np.mean(np.square(states)), F + (1 - eta)**(2 * k) * (9 - F))
ee, ss = sp.symbols('e s', positive=True)
c.exact('Thm 11.20 fixed point algebra', ee**2 * ss / (1 - (1 - ee)**2), ee * ss / (2 - ee))
# Proposition 11.22
gs = rng.normal(size=6)
for t, (m, v, mh, vh, step) in enumerate(adam_steps(gs), 1):
    w1 = np.array([0.1 * 0.9**(t - s) / (1 - 0.9**t) for s in range(1, t + 1)])
    w2 = np.array([0.001 * 0.999**(t - s) / (1 - 0.999**t) for s in range(1, t + 1)])
    c.close('Prop 11.22(i) t=%d' % t, [w1.sum(), w2.sum(), w1 @ gs[:t], w2 @ gs[:t]**2], [1, 1, mh, vh])
for t, (m, v, mh, vh, step) in enumerate(adam_steps([-2.5] * 5), 1):
    c.close('Prop 11.22(ii) t=%d' % t, [mh, vh], [-2.5, 6.25])
c.close('D3 first moment after one step', adam_steps([1])[0][0], 0.1)
# Theorem 11.23
base = adam_steps([3, -1, 2])
for s_ in (0.01, 10, 1000):
    c.close('Thm 11.23(ii) scale %g' % s_, [r_[4] for r_ in adam_steps([3 * s_, -s_, 2 * s_])], [r_[4] for r_ in base])
# Worked example 3
r = adam_steps([3, 1], eta=0.05)
c.close('D3 ex3 t=1', r[0], [0.3, 0.009, 3, 9, -0.05]); c.close('D3 ex3 t=2 m v', r[1][:2], [0.37, 0.009991])
c.close('D3 ex3 t=2 corrected', r[1][2:4], [1.947, 4.998], 1e-3); c.close('D3 ex3 t=2 step', r[1][4], -0.0436, 2e-3)
c.close('D3 ex3 sqrt vhat2', np.sqrt(r[1][3]), 2.236, 1e-3)
c.close('D3 ex3 denominators', [1 - 0.9**2, 1 - 0.999**2], [0.19, 0.001999])
c.close('D3 ex3 uncorrected step', 0.05 * 0.3 / np.sqrt(0.009), 0.158, 2e-3)
c.close('D3 ex3 factor', (1 - 0.9) / np.sqrt(1 - 0.999), 3.16, 1e-3)
ratios = [(1 - 0.9**t) / np.sqrt(1 - 0.999**t) for t in (1, 2, 3)]
c.true('D3 uncorrected steps 2 and 3 are further off', ratios[0] < ratios[1] < ratios[2])
c.close('D3 two scales SGD', 0.05 * np.array([0.02, 50]), [0.001, 2.5]); c.close('D3 two scales ratio', 2.5 / 0.001, 2500)
c.close('D3 two scales Adam', [adam_steps([0.02], eta=0.05)[0][4], adam_steps([50], eta=0.05)[0][4]], [-0.05, -0.05])
c.close('D3 eps effect', 0.05 * 1e-9 / (1e-9 + 1e-8), 0.0045, 2e-2)
# Day 3 python block
c.close('D3 block', [-r_[4] for r_ in r], [0.05, 0.0436], 2e-3)
# Practice A1, A2
ga = np.array([1 * (2 - 3), 3 * (6 - 3)])
c.close('D3 A1 gradients', ga, [-1, 9]); c.close('D3 A1 mean, variance', [ga.mean(), ga.var()], [4, 25])
c.close('D3 A1 updates', [2 - 0.2 * 4, 2 - 0.2 * ga[0]], [1.2, 2.2])
pr = [(ga[i] + ga[j]) / 2 for i in range(2) for j in range(2)]
c.close('D3 A2 means', pr, [-1, 4, 4, 9]); c.close('D3 A2 mean, variance', [np.mean(pr), np.var(pr)], [4, 12.5])
# Practice B1
rB = adam_steps([-4, -2], eta=0.01)
c.close('D3 B1 t=1', rB[0], [-0.4, 0.016, -4, 16, 0.01]); c.close('D3 B1 t=2 m v', rB[1][:2], [-0.56, 0.019984])
c.close('D3 B1 t=2 corrected', rB[1][2:4], [-2.947, 9.997], 1e-3); c.close('D3 B1 sqrt', np.sqrt(rB[1][3]), 3.162, 1e-3)
c.close('D3 B1 step 2', rB[1][4], 0.00932, 2e-3)
# Practice C1
aC = np.array([0, 3, 9.]); s2C = aC.var()
c.close('D3 C1 mean variance', [aC.mean(), s2C], [4, 14])
c.close('D3 C1 floors', [0.1 * s2C / 1.9, 0.05 * s2C / 1.95, 0.1 * s2C / (4 * 1.9)], [14 / 19, 0.359, 7 / 38], 2e-3)
c.close('D3 C1 decimals', [14 / 19, 7 / 38], [0.737, 0.184], 2e-3)
c.close('D3 C1 mean-error factors', [1 - 0.1, 1 - 0.05], [0.9, 0.95])
# Practice D1, E1
c.close('D3 D1 correct', adam_steps([5], eta=0.02)[0], [0.5, 0.025, 5, 25, -0.02])
c.close('D3 D1 student', 0.02 * 0.5 / np.sqrt(0.025), 0.0632, 1e-3)
c.close('D3 E1 SGD', 0.05 * np.array([4e-4, 0.2]), [2e-5, 0.01]); c.close('D3 E1 ratio', 0.01 / 2e-5, 500)
c.close('D3 E1 Adam', [0.05 * gg / (gg + 1e-8) for gg in (4e-4, 0.2)], [0.05, 0.05], 1e-4)


# ==== Days 4 and 5 ====
R = sp.Rational


def d4_soft(z, t):
    return np.sign(z) * np.maximum(np.abs(z) - t, 0)


def d4_argmin(fun, lo=-10.0, hi=10.0, rounds=5):
    """Minimiser of a convex function of one variable by repeated grid refinement."""
    for _ in range(rounds):
        g = np.linspace(lo, hi, 4001)
        k = int(np.argmin(fun(g)))
        lo, hi = g[max(k - 2, 0)], g[min(k + 2, 4000)]
    return g[k]


def d5_grid_min(fun, feasible, xlim, ylim, n=801):
    """Smallest value of fun on the feasible points of a grid, and the point."""
    X, Y = np.meshgrid(np.linspace(*xlim, n), np.linspace(*ylim, n))
    Z = np.where(feasible(X, Y), fun(X, Y), np.inf)
    k = np.unravel_index(np.argmin(Z), Z.shape)
    return Z[k], np.array([X[k], Y[k]])


# =================================================================== Day 4
# ---- plan-block Check line (verified, not new material)
for cc, want in [(1, (0, 1, 1)), (R(4, 5), (R(-2, 5), R(16, 25), R(4, 5)))]:
    bias, var = (cc - 1) * 2, cc ** 2 * 1
    c.exact('D4 plan (a) bias, variance, MSE', sp.Matrix([bias, var, bias ** 2 + var]), sp.Matrix(want))
w, lam = sp.symbols('w lam')
ws = sp.solve(sp.diff((w - 2) ** 2 / 2 + lam * w ** 2 / 2, w), w)[0]
c.exact('D4 plan (b) minimiser', ws, 2 / (1 + lam))
c.exact('D4 plan (b) at lambda 3/2', ws.subs(lam, R(3, 2)), R(4, 5))
for z, soft, ridge in [(2, 0.5, 0.8), (1, 0.0, 0.4)]:
    c.close('D4 plan (c) soft-threshold', d4_argmin(lambda g: 0.5 * (g - z) ** 2 + 1.5 * np.abs(g)), soft, 1e-6)
    c.close('D4 plan (c) formula', d4_soft(z, 1.5), soft)
    c.close('D4 plan (c) l2', z / 2.5, ridge)
s = sp.symbols('s', positive=True)
gauss = sp.exp(-w ** 2 / (2 * s ** 2)) / (s * sp.sqrt(2 * sp.pi))
c.exact('D4 plan (d) Gaussian penalty', sp.expand_log(-sp.log(gauss) + sp.log(gauss.subs(w, 0)), force=True), w ** 2 / (2 * s ** 2))
a = sp.symbols('a', positive=True)
lap = sp.exp(-a / s) / (2 * s)
c.exact('D4 plan (d) Laplace penalty, a = |w|', sp.expand_log(-sp.log(lap) + sp.log(lap.subs(a, 0)), force=True), a / s)

# ---- Sections 1 and 2: decomposition, prediction error, shrinking
rng = np.random.default_rng(11)
vals, p = rng.normal(size=6), rng.random(6)
p /= p.sum()
theta = 0.7
mean = p @ vals
c.close('D4 decomposition on a random discrete estimator', p @ (vals - theta) ** 2, (mean - theta) ** 2 + p @ (vals - mean) ** 2)
eps, tau2 = np.array([-0.5, 0.5]), 0.25
lhs = sum(pi * 0.5 * (theta + e - v) ** 2 for v, pi in zip(vals, p) for e in eps)
c.close('D4 prediction error', lhs, tau2 + (mean - theta) ** 2 + p @ (vals - mean) ** 2)
mu, s2, cs = sp.symbols('mu s2 cs', positive=True)
mse = (cs - 1) ** 2 * mu ** 2 + cs ** 2 * s2
best = sp.solve(sp.diff(mse, cs), cs)[0]
c.exact('D4 best factor', best, mu ** 2 / (mu ** 2 + s2))
c.exact('D4 best MSE', mse.subs(cs, best), mu ** 2 * s2 / (mu ** 2 + s2))
c.exact('D4 MSE at the mirror point', mse.subs(cs, 2 * best - 1), s2)
c.exact('D4 MSE at 1', mse.subs(cs, 1), s2)

# Worked example 1: all eight samples of three observations equal to 1 or 7
obs = np.array(np.meshgrid([1, 7], [1, 7], [1, 7])).reshape(3, -1)
means = obs.mean(axis=0)
c.close('D4 ex1 mu and sigma^2', [np.mean([1, 7]), np.var([1, 7])], [4, 9])
c.close('D4 ex1 mean and variance of the average', [means.mean(), means.var()], [4, 3])
for cc, bias, var, m in [(1, 0, 3, 3), (0.75, -1, 27 / 16, 43 / 16), (0.5, -2, 0.75, 4.75)]:
    est = cc * means
    c.close('D4 ex1 bias, variance, MSE at c=%g' % cc, [est.mean() - 4, est.var(), np.mean((est - 4) ** 2)], [bias, var, m])
c.close('D4 ex1 rounded MSE', 43 / 16, 2.69, 2e-3)
c.exact('D4 ex1 c*', best.subs({mu: 4, s2: 3}), R(16, 19))
c.exact('D4 ex1 MSE at c*', mse.subs({mu: 4, s2: 3, cs: R(16, 19)}), R(48, 19))
c.close('D4 ex1 MSE at c* rounded', 48 / 19, 2.53, 2e-3)
c.exact('D4 ex1 left end of the good interval', 2 * R(16, 19) - 1, R(13, 19))
c.true('D4 ex1 3/4 inside, 1/2 outside', R(13, 19) < R(3, 4) < 1 and R(1, 2) < R(13, 19))

# ---- Section 3: penalties and ridge
z = sp.symbols('z')
c.exact('D4 one-number ridge', sp.solve(sp.diff((w - z) ** 2 / 2 + lam * w ** 2 / 2, w), w)[0], z / (1 + lam))
A = rng.normal(size=(6, 3)); A[:, 2] = A[:, 0] + A[:, 1]          # dependent columns
bb, L = rng.normal(size=6), 0.3
M = A.T @ A + L * np.eye(3)
wl = np.linalg.solve(M, A.T @ bb)
J = lambda v: 0.5 * np.sum((A @ v - bb) ** 2) + 0.5 * L * v @ v
for _ in range(5):
    v = rng.normal(size=3)
    c.close('D4 ridge expansion', J(v), J(wl) + 0.5 * (v - wl) @ M @ (v - wl))
U, S, Vt = np.linalg.svd(A, full_matrices=False)
c.close('D4 ridge by the SVD', sum(S[i] / (S[i] ** 2 + L) * (U[:, i] @ bb) * Vt[i] for i in range(3)), wl)
g = A.T @ (A @ wl - bb)
c.close('D4 weight-decay step', wl - 0.1 * (g + L * wl), (1 - 0.1 * L) * wl - 0.1 * g)

# ---- Section 4: soft-thresholding
for _ in range(40):
    zz, t = rng.uniform(-4, 4), rng.uniform(0, 2)
    c.close('D4 soft-threshold minimises', d4_argmin(lambda g: 0.5 * (g - zz) ** 2 + t * np.abs(g)), d4_soft(zz, t), 1e-6)
zv = np.array([3, -0.5, 1.2, -1.6])
c.close('D4 ex2 l1 row', d4_soft(zv, 0.8), [2.2, 0, 0.4, -0.8])
c.close('D4 ex2 l2 row', zv / 1.8, [1.667, -0.278, 0.667, -0.889], 1e-3)
Q = np.linalg.qr(rng.normal(size=(5, 3)))[0]
bq = rng.normal(size=5)
zq = Q.T @ bq
for _ in range(3):
    v = rng.normal(size=3)
    c.close('D4 orthonormal columns split', np.sum((Q @ v - bq) ** 2) - np.sum((v - zq) ** 2), bq @ bq - zq @ zq)
c.close('D4 figure minima at z=0.5', [d4_soft(0.5, 0.8), 0.5 / 1.8], [0, 0.278], 1e-3)

# ---- Section 5: ISTA
H, b = np.array([[2.0, 1.0], [1.0, 2.0]]), np.array([4.0, 1.0])
c.close('D4 ex3 eigenvalues', np.linalg.eigvalsh(H), [1, 3])
wk = np.zeros(2)
rows = [([0, 0], [-4, -1], [1, 0.25], [0.75, 0]),
        ([0.75, 0], [-2.5, -0.25], [1.375, 0.0625], [1.125, 0]),
        ([1.125, 0], [-1.75, 0.125], [1.5625, -0.03125], [1.3125, 0])]
for w0, grad, before, after in rows:
    c.close('D4 ex3 w_k', wk, w0)
    c.close('D4 ex3 gradient', H @ wk - b, grad)
    c.close('D4 ex3 before threshold', wk - 0.25 * (H @ wk - b), before)
    wk = d4_soft(wk - 0.25 * (H @ wk - b), 0.25)
    c.close('D4 ex3 next iterate', wk, after)
for _ in range(60):
    wk = d4_soft(wk - 0.25 * (H @ wk - b), 0.25)
c.close('D4 ex3 limit', wk, [1.5, 0])
c.close('D4 ex3 gradient at the limit', H @ wk - b, [-1, 0.5])
c.close('D4 ex3 unpenalised', np.linalg.solve(H, b), [7 / 3, -2 / 3])
c.close('D4 ex3 ridge', np.linalg.solve(H + np.eye(2), b), [11 / 8, -1 / 8])
# fixed points and conditions on random problems, checked against random competitors
for trial in range(5):
    B = rng.normal(size=(6, 4)); yr = rng.normal(size=6); L = 0.8
    F = lambda v: 0.5 * np.sum((B @ v - yr) ** 2) + L * np.sum(np.abs(v))
    eta = 1 / np.linalg.eigvalsh(B.T @ B).max()
    v = np.zeros(4)
    for _ in range(20000):
        v = d4_soft(v - eta * B.T @ (B @ v - yr), eta * L)
    g = B.T @ (B @ v - yr)
    ok = all(abs(g[j] + L * np.sign(v[j])) < 1e-7 if v[j] != 0 else abs(g[j]) <= L + 1e-7 for j in range(4))
    c.true('D4 ISTA limit satisfies the conditions', ok)
    c.true('D4 ISTA limit beats random points', all(F(v) <= F(v + 0.1 * rng.normal(size=4)) + 1e-12 for _ in range(200)))

# ---- Section 6: MAP
ys = np.array([3, 1, 2.4, 0.8])
c.close('D4 ex4 mean', ys.mean(), 1.8)
for v in (-1.0, 0.3, 2.0):
    c.close('D4 ex4 loss identity', 0.5 * np.sum((v - ys) ** 2) - 2 * (v - ys.mean()) ** 2, 0.5 * np.sum((ys - ys.mean()) ** 2))
nll = lambda g: sum((yi - g) ** 2 for yi in ys) / (2 * 4)          # tau = 2
c.close('D4 ex4 Gaussian MAP', d4_argmin(lambda g: nll(g) + g ** 2 / (2 * 1)), 0.9, 1e-6)
c.close('D4 ex4 Gaussian lambda', 4 / 1, 4)
c.close('D4 ex4 Laplace beta 0.5', d4_argmin(lambda g: nll(g) + np.abs(g) / 0.5), 0.0, 1e-6)
c.close('D4 ex4 Laplace beta 2', d4_argmin(lambda g: nll(g) + np.abs(g) / 2), 1.3, 1e-6)
c.close('D4 ex4 lambdas and thresholds', [4 / 0.5, 4 / 2, d4_soft(1.8, 2), d4_soft(1.8, 0.5)], [8, 2, 0, 1.3])
c.close('D4 ex4 general Gaussian formula', 4 * 1 / (4 * 1 + 4) * 1.8, 0.9)
c.close('D4 ex4 general Laplace formula', [d4_soft(1.8, 4 / (4 * 0.5)), d4_soft(1.8, 4 / (4 * 2))], [0, 1.3])

# ---- Section 7: the printed values of the code block
wk = np.zeros(2)
for _ in range(30):
    wk = d4_soft(wk - 0.25 * (H @ wk - b), 0.25)
c.close('D4 code ISTA', wk, [1.5, 0], 1e-6)
c.close('D4 code MSE values', [np.mean((cc * means - 4) ** 2) for cc in (1, 0.75, 0.5)], [3, 2.6875, 4.75])

# ---- Practice
c.close('D4 A1 MSEs', [0 ** 2 + 7, (9 - 10) ** 2 + 4], [7, 5])
za = np.array([0.3, -0.9, 1.7, -0.45])
c.close('D4 A2 l1', d4_soft(za, 0.5), [0, -0.4, 1.2, 0])
c.close('D4 A2 l2', za / 1.5, [0.2, -0.6, 1.133, -0.3], 1e-3)
A = np.array([[1, 0], [1, 1], [0, 1]]); bv = np.array([2, 3, 1])
c.close('D4 B1 normal matrix and right side', np.column_stack([A.T @ A, A.T @ bv]), [[2, 1, 5], [1, 2, 4]])
ls = np.linalg.solve(A.T @ A, A.T @ bv)
rd = np.linalg.solve(A.T @ A + np.eye(2), A.T @ bv)
c.close('D4 B1 least squares', ls, [2, 1]); c.close('D4 B1 exact fit', A @ ls, bv)
c.close('D4 B1 ridge', rd, [11 / 8, 7 / 8])
c.close('D4 B1 lengths', [np.linalg.norm(ls), np.linalg.norm(rd)], [2.236, 1.630], 5e-4)
c.close('D4 B1 length formulas', [np.linalg.norm(ls), np.linalg.norm(rd)], [np.sqrt(5), np.sqrt(170) / 8])
c.close('D4 B1 eigenvalues', [np.linalg.eigvalsh(A.T @ A), np.linalg.eigvalsh(A.T @ A + np.eye(2))], [[1, 3], [2, 4]])
for d, f in [(np.array([1, 1]), 3 / 4), (np.array([1, -1]), 1 / 2)]:
    c.close('D4 B1 shrink factor along %s' % d, rd @ d, f * (ls @ d))
c.close('D4 B2 Laplace', [0.5 ** 2 / 0.25, d4_soft(0.7, 1), d4_soft(-1.9, 1)], [1, 0, -0.9])
c.close('D4 B2 Gaussian', [0.5 ** 2 / 0.5 ** 2, 0.7 / 2, -1.9 / 2], [1, 0.35, -0.95])
for zz, t, m in [(4, 1, 0.5), (-2.5, 0.7, 1.3), (0.4, 1, 0.2)]:
    c.close('D4 C1 both penalties', d4_argmin(lambda g: 0.5 * (g - zz) ** 2 + t * np.abs(g) + 0.5 * m * g ** 2), d4_soft(zz, t) / (1 + m), 1e-6)
c.close('D4 C1 value', d4_soft(4, 1) / 1.5, 2)
c.close('D4 D1 MSEs', [mse.subs({mu: 6, s2: 2, cs: 1}), float(mse.subs({mu: 6, s2: 2, cs: R(1, 2)}))], [2, 9.5])
c.exact('D4 D1 c*', best.subs({mu: 6, s2: 2}), R(18, 19))
c.exact('D4 D1 left end', 2 * R(18, 19) - 1, R(17, 19))
we, ge = np.array([0.9, -0.05, 0.02]), np.array([0.5, 0.2, -0.1])
c.close('D4 E1 gradient step', we - 0.1 * ge, [0.85, -0.07, 0.03])
c.close('D4 E1 ISTA step', d4_soft(we - 0.1 * ge, 0.1), [0.75, 0, 0])
c.close('D4 E1 weight decay', (1 - 0.1 * 1) * we - 0.1 * ge, [0.76, -0.065, 0.028])

# ---- Self-test and Go further
c.close('D4 self-test 2', d4_argmin(lambda g: 0.5 * (g - 6) ** 2 + g ** 2), 2, 1e-6)
c.close('D4 self-test 3', d4_soft(np.array([5, -1, -7]), 2), [3, 0, -5])
c.close('D4 self-test 4', 0.2 * 0.5, 0.1)
for L, zero in [(4.0, True), (5.0, True), (3.9, False)]:
    v = np.zeros(2)
    for _ in range(200):
        v = d4_soft(v - 0.25 * (H @ v - b), 0.25 * L)
    c.true('D4 lasso solution is zero exactly from lambda 4 (%g)' % L, bool(np.all(v == 0)) == zero)

# =================================================================== Day 5
# ---- plan-block Check line (verified, not new material)
px, py, l, mu1 = sp.symbols('px py l mu1', real=True)
sol = sp.solve([2 * px - l, 2 * py - l, px + py - 1], [px, py, l], dict=True)[0]
c.exact('D5 plan (a)', sp.Matrix([sol[px], sol[py], sol[px] ** 2 + sol[py] ** 2, sol[l]]), sp.Matrix([R(1, 2), R(1, 2), R(1, 2), 1]))
c.exact('D5 plan (a) by substitution', sp.solve(sp.diff(px ** 2 + (1 - px) ** 2, px), px)[0], R(1, 2))
c.exact('D5 plan (b) multiplier', sp.solve((R(1, 2) - 2) + mu1, mu1)[0], R(3, 2))
c.close('D5 plan (b) minimiser', d4_argmin(lambda g: 0.5 * (g - 2) ** 2, 0, 0.5), 0.5, 1e-9)
fp = lambda v: (v - 2) + v
c.exact('D5 plan (c) unconstrained', sp.solve(fp(w), w)[0], 1)
c.close('D5 plan (c) gradient, step, projection', [fp(0.4), 0.4 - 0.5 * fp(0.4), np.clip(0.4 - 0.5 * fp(0.4), 0, 0.5)], [-1.2, 1.0, 0.5])

# ---- Section 1
c.close('D5 minimise x on x >= 1', d4_argmin(lambda g: g, 1, 10), 1)

# ---- Section 2
sol = sp.solve([2 * px - l, 8 * py - 2 * l, px + 2 * py - 6], [px, py, l], dict=True)[0]
c.exact('D5 ex1 solution', sp.Matrix([sol[px], sol[py], sol[l], sol[px] ** 2 + 4 * sol[py] ** 2]), sp.Matrix([3, R(3, 2), 6, 18]))
sub = sp.expand((6 - 2 * py) ** 2 + 4 * py ** 2)
c.exact('D5 ex1 substituted', sub, 8 * py ** 2 - 24 * py + 36)
c.exact('D5 ex1 derivative', sp.diff(sub, py), 16 * py - 24)
c.exact('D5 ex1 other point value and rate', sp.Matrix([5 ** 2 + 4 * R(1, 2) ** 2, 10 * -2 + 4 * 1]), sp.Matrix([26, -16]))
c.true('D5 ex1 other point is feasible, gradient not parallel', 5 + 2 * 0.5 == 6 and 10 * 2 - 4 * 1 != 0)
sols = sp.solve([3 - 2 * l * px, 4 - 2 * l * py, px ** 2 + py ** 2 - 25], [px, py, l], dict=True)
got = sorted((s_[l], s_[px], s_[py], 3 * s_[px] + 4 * s_[py]) for s_ in sols)
c.true('D5 ex2 two candidates', got == [(-R(1, 2), -3, -4, -25), (R(1, 2), 3, 4, 25)])
th = np.linspace(0, 2 * np.pi, 100001)
vals_c = 15 * np.cos(th) + 20 * np.sin(th)
c.close('D5 ex2 extremes on a fine circle', [vals_c.max(), vals_c.min()], [25, -25], 1e-6)

# ---- Section 3
cr = sp.symbols('cr')
sol = sp.solve([2 * px - l, 8 * py - 2 * l, px + 2 * py - cr], [px, py, l], dict=True)[0]
pc = sp.simplify(sol[px] ** 2 + 4 * sol[py] ** 2)
c.exact('D5 price: solution', sp.Matrix([sol[px], sol[py], pc]), sp.Matrix([cr / 2, cr / 4, cr ** 2 / 2]))
c.exact('D5 price: derivative is the multiplier', sp.diff(pc, cr), sol[l])
c.close('D5 price: values at 6 and 6.1', [float(pc.subs(cr, 6)), float(pc.subs(cr, R(61, 10)))], [18, 18.605])
# penalty as a constraint: minimise 0.5|w - z|^2 + lam |w|_1 also solves the diamond problem
zz2, L = np.array([1.7, -0.6]), 0.9
ws2 = d4_soft(zz2, L)
val, _ = d5_grid_min(lambda X, Y: 0.5 * ((X - zz2[0]) ** 2 + (Y - zz2[1]) ** 2),
                     lambda X, Y: np.abs(X) + np.abs(Y) <= np.abs(ws2).sum() + 1e-12, (-2, 2), (-2, 2))
c.close('D5 penalty and constraint', val, 0.5 * np.sum((ws2 - zz2) ** 2), 1e-3)

# ---- Section 4: box conditions, a failing case, worked example 3
H = np.array([[2.0, 1.0], [1.0, 2.0]])
for trial in range(6):
    b = rng.uniform(-3, 5, size=2)
    v = np.zeros(2)
    for _ in range(500):
        v = np.clip(v - (H @ v - b) / 3, 0, 1)
    g = H @ v - b
    up, low = np.maximum(-g, 0), np.maximum(g, 0)
    c.close('D5 box stationarity', g + up - low, [0, 0], 1e-7)
    c.close('D5 box complementary slackness', np.concatenate([up * (v - 1), low * (-v)]), [0, 0, 0, 0], 1e-7)
c.true('D5 no multiplier for x on x^2 <= 0', sp.solve(1 + mu1 * 0, mu1) == [])
obj = (px - 3) ** 2 / 2 + (py - 2) ** 2 / 2
cases = {'none': ([], (3, 2, 0, 0)), 'g2': ([px - R(5, 2)], (R(5, 2), 2, 0, R(1, 2))),
         'g1': ([px + py - 3], (2, 1, 1, 0)), 'both': ([px + py - 3, px - R(5, 2)], (R(5, 2), R(1, 2), R(3, 2), -1))}
m1, m2 = sp.symbols('m1 m2')
for name, (act, want) in cases.items():
    eqs = [px - 3 + m1 + m2, py - 2 + m1] + act
    if name in ('none', 'g2'):
        eqs.append(m1)
    if name in ('none', 'g1'):
        eqs.append(m2)
    s_ = sp.solve(eqs, [px, py, m1, m2], dict=True)[0]
    c.exact('D5 ex3 case %s' % name, sp.Matrix([s_[px], s_[py], s_[m1], s_[m2]]), sp.Matrix(want))
c.exact('D5 ex3 infeasible sums', sp.Matrix([3 + 2, R(5, 2) + 2]), sp.Matrix([5, R(9, 2)]))
c.exact('D5 ex3 values', sp.Matrix([obj.subs({px: 2, py: 1}), obj.subs({px: R(5, 2), py: R(1, 2)})]), sp.Matrix([1, R(5, 4)]))
val, pt = d5_grid_min(lambda X, Y: ((X - 3) ** 2 + (Y - 2) ** 2) / 2, lambda X, Y: (X + Y <= 3 + 1e-9) & (X <= 2.5), (0, 4), (0, 4))
c.close('D5 ex3 grid minimum', [val, pt[0], pt[1]], [1, 2, 1], 1e-6)
for cval in (2.8, 3.0, 3.2):
    val, _ = d5_grid_min(lambda X, Y: ((X - 3) ** 2 + (Y - 2) ** 2) / 2, lambda X, Y: (X + Y <= cval + 1e-9) & (X <= 2.5), (0, 4), (0, 4), 2001)
    c.close('D5 ex3 minimum with right side %g' % cval, val, (5 - cval) ** 2 / 4, 1e-5)
c.exact('D5 ex3 derivative in c', sp.diff((5 - cr) ** 2 / 4, cr).subs(cr, 3), -1)

# ---- Section 5: projection and projected gradient
for _ in range(20):
    yv = rng.uniform(-3, 3, size=3); zc = np.clip(yv, -1, 1)
    c.true('D5 projection inequality on a box', all((yv - zc) @ (rng.uniform(-1, 1, 3) - zc) <= 1e-12 for _ in range(50)))
    a2 = rng.uniform(-3, 3, size=3)
    c.true('D5 projection does not increase distances', np.linalg.norm(np.clip(a2, -1, 1) - zc) <= np.linalg.norm(a2 - yv) + 1e-12)
b = np.array([4.2, 2.4])
f4 = lambda v: 0.5 * v @ H @ v - b @ v
c.close('D5 ex4 unconstrained', np.linalg.solve(H, b), [2, 0.2])
wk = np.zeros(2)
for grad, before, after in [([-4.2, -2.4], [1.4, 0.8], [1, 0.8]), ([-1.4, 0.2], [1.467, 0.733], [1, 0.733]),
                            ([-1.467, 0.067], [1.489, 0.711], [1, 0.711])]:
    c.close('D5 ex4 gradient', H @ wk - b, grad, 5e-4)
    c.close('D5 ex4 before clipping', wk - (H @ wk - b) / 3, before, 5e-4)
    wk = np.clip(wk - (H @ wk - b) / 3, 0, 1)
    c.close('D5 ex4 after clipping', wk, after, 5e-4)
errs, wk = [], np.zeros(2)
for _ in range(5):
    wk = np.clip(wk - (H @ wk - b) / 3, 0, 1); errs.append(wk[1] - 0.7)
c.close('D5 ex4 error divides by 3', np.array(errs[1:]) / np.array(errs[:-1]), [1 / 3] * 4, 1e-9)
for _ in range(30):
    wk = np.clip(wk - (H @ wk - b) / 3, 0, 1)
c.close('D5 ex4 limit and gradient', np.concatenate([wk, H @ wk - b]), [1, 0.7, -1.5, 0])
c.close('D5 ex4 values', [f4(np.array([1, 0.2])), f4(np.array([1, 0.7]))], [-3.44, -3.69])
val, pt = d5_grid_min(lambda X, Y: X * X + X * Y + Y * Y - 4.2 * X - 2.4 * Y, lambda X, Y: X <= 1, (0, 1), (0, 1), 1001)
c.close('D5 ex4 grid minimum', [val, pt[0], pt[1]], [-3.69, 1, 0.7], 1e-9)

# ---- Section 6: the code block
K = np.array([[2, 0, -1], [0, 8, -2], [1, 2, 0]])
c.close('D5 code linear system', np.linalg.solve(K, [0, 0, 6]), [3, 1.5, 6])

# ---- Practice
sol = sp.solve([4 * px - l, 2 * py - l, px + py - 6], [px, py, l], dict=True)[0]
c.exact('D5 A1', sp.Matrix([sol[px], sol[py], sol[l], 2 * sol[px] ** 2 + sol[py] ** 2]), sp.Matrix([2, 4, 8, 24]))
c.exact('D5 A1 by substitution', sp.solve(sp.diff(2 * px ** 2 + (6 - px) ** 2, px), px)[0], 2)
d = lambda v: 2 * (v - 5)
v1 = np.clip(1.5 - 0.25 * d(1.5), 1, 3)
c.close('D5 A2 steps', [d(1.5), 1.5 - 0.25 * d(1.5), v1, d(v1), v1 - 0.25 * d(v1), np.clip(v1 - 0.25 * d(v1), 1, 3), -d(3)],
        [-7, 3.25, 3, -4, 4, 3, 4])
sol = sp.solve([2 * px - mu1, 2 * py - 2 * mu1, cr - px - 2 * py], [px, py, mu1], dict=True)[0]
pc = sp.simplify(sol[px] ** 2 + sol[py] ** 2)
c.exact('D5 B1', sp.Matrix([sol[px], sol[py], sol[mu1], pc]).subs(cr, 5), sp.Matrix([1, 2, 2, 5]))
c.exact('D5 B1 minimum as a function of c', pc, cr ** 2 / 5)
c.exact('D5 B1 rate', sp.diff(pc, cr).subs(cr, 5), 2)
zc = np.array([3.0, 4.0]); wd = 2 * zc / 5
c.close('D5 C1 projection onto the disc', wd, [1.2, 1.6])
c.close('D5 C1 multiplier and stationarity', wd - zc + 2 * 0.75 * wd, [0, 0])
c.close('D5 C1 multiplier formula', 0.5 * (5 / 2 - 1), 0.75)
val, pt = d5_grid_min(lambda X, Y: ((X - 3) ** 2 + (Y - 4) ** 2) / 2, lambda X, Y: X * X + Y * Y <= 4 + 1e-9, (-2, 2), (-2, 2), 2001)
c.close('D5 C1 grid minimum', val, 4.5, 1e-2)
c.close('D5 D1 values', [sp.solve(3 + mu1, mu1)[0], 0.5 * (8 - 5) ** 2, d4_argmin(lambda g: 0.5 * (g - 5) ** 2, -10, 8)], [-3, 4.5, 5], 1e-6)
va, vb = sp.symbols('va vb')
sol = sp.solve([2 * va - l, 6 * vb - l, va + vb - 1], [va, vb, l], dict=True)[0]
c.exact('D5 E1', sp.Matrix([sol[va], sol[vb], sol[l], sol[va] ** 2 + 3 * sol[vb] ** 2]), sp.Matrix([R(3, 4), R(1, 4), R(3, 2), R(3, 4)]))

# ---- Self-test and Go further
sol = sp.solve([2 * px - l, 6 * py + l, px - py - 4], [px, py, l], dict=True)[0]
c.exact('D5 self-test 2', sp.Matrix([sol[px], sol[py], sol[l]]), sp.Matrix([3, -1, 6]))
c.close('D5 self-test 4', np.clip([3, -2, 0.5], -1, 1), [1, -1, 0.5])
c.close('D5 self-test 5', [d4_argmin(lambda g: (g + 3) ** 2, 0, 10), 2 * (0 + 3)], [0, 6])
ws3 = d4_soft(np.array([3.0, 1.0]), 1.2)
c.close('D5 Go further soft-threshold', ws3, [1.8, 0])
val, pt = d5_grid_min(lambda X, Y: ((X - 3) ** 2 + (Y - 1) ** 2) / 2, lambda X, Y: np.abs(X) + np.abs(Y) <= 1.8 + 1e-9, (-2, 2), (-2, 2), 2001)
c.close('D5 Go further diamond problem', [val, pt[0], pt[1]], [0.5 * (1.2 ** 2 + 1), 1.8, 0], 2e-3)


# ==== Computational lab ====
# ---- every lab block runs alone and prints its Expected output
lab_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                        'docs', 'weeks', 'week-11-optimization', 'lab.md')
with open(lab_path, encoding='utf8') as lab_file:
    lab_text = lab_file.read()
lab_codes = re.findall(r'```python\n(.*?)```', lab_text, flags=re.S)
lab_wants = re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', lab_text, flags=re.S)
c.true('LAB six labs with code and expected output', len(lab_codes) == 6 and len(lab_wants) == 6)
lab_outs = []
for lab_k, (lab_code, lab_want) in enumerate(zip(lab_codes, lab_wants), 1):
    c.true('LAB %d block has at most 15 lines' % lab_k, len(lab_code.rstrip().split('\n')) <= 15)
    lab_run = subprocess.run([sys.executable, '-c', lab_code], capture_output=True, text=True, timeout=60, cwd='/tmp')
    lab_outs.append(lab_run.stdout)
    lab_ok, lab_why = same_output(lab_run.stdout, lab_want)
    c.true('LAB %d output matches the Expected output block (%s)' % (lab_k, lab_why), lab_run.returncode == 0 and lab_ok)

# ---- Lab 1: eigenvalues, factors, limit, best step, step counts
lab_H = sp.Matrix([[5, 4], [4, 5]])
c.exact('LAB1 eigenvalues', sp.Matrix(sorted(lab_H.eigenvals())), sp.Matrix([1, 9]))
c.exact('LAB1 limit of the step', sp.Rational(2, 9), 2 / sp.Integer(max(lab_H.eigenvals())))
c.exact('LAB1 best step', sp.Rational(2, 1 + 9), sp.Rational(1, 5))
c.exact('LAB1 best factor', sp.Rational(9 - 1, 9 + 1), sp.Rational(4, 5))
c.exact('LAB1 both factors at the best step', sp.Matrix([1 - sp.Rational(1, 5), 1 - sp.Rational(9, 5)]),
        sp.Matrix([sp.Rational(4, 5), -sp.Rational(4, 5)]))
c.close('LAB1 factors at 0.1 and 0.22', [1 - 0.1, 1 - 0.9, 1 - 0.22, 1 - 9 * 0.22], [0.9, 0.1, 0.78, -0.98])
c.true('LAB1 0.22 is inside the range and 0.23 is not', 0.22 < 2 / 9 < 0.23)
lab_x0 = np.array([3.0, 1.0])
lab_vals, lab_vecs = np.linalg.eigh(np.array(lab_H, dtype=float))
lab_coef = lab_vecs.T @ lab_x0


def lab_error(lab_eta, lab_n):
    """Distance from the minimiser after lab_n steps, from the eigen-decomposition."""
    return np.linalg.norm(lab_coef * (1 - lab_eta * lab_vals) ** lab_n)


for lab_eta, lab_steps in ((0.1, 80), (0.2, 42), (0.22, 451)):
    c.true('LAB1 first step below e0/10^4 for eta = %g' % lab_eta,
           lab_error(lab_eta, lab_steps) < 1e-4 * np.linalg.norm(lab_x0) <= lab_error(lab_eta, lab_steps - 1))
c.close('LAB1 errors after 60 steps', [lab_error(lab_e, 60) for lab_e in (0.1, 0.2, 0.22, 0.23)],
        [2.54e-3, 4.85e-6, 8.42e-1, 1.64e2], 5e-3)

# ---- Lab 2: recurrence roots, overshoot, step counts
lab_r = sp.symbols('lab_r')


def lab_roots(lab_eta, lab_beta, lab_lam):
    return sp.roots(sp.Poly(lab_r**2 - (1 + lab_beta - lab_eta * lab_lam) * lab_r + lab_beta, lab_r))


c.exact('LAB2 plain best step', sp.Rational(2, 1 + 25), sp.Rational(1, 13))
c.exact('LAB2 plain best factor', max(abs(1 - sp.Rational(1, 13) * lab_l) for lab_l in (1, 25)), sp.Rational(12, 13))
c.exact('LAB2 classical step', sp.Rational(4, (5 + 1)**2), sp.Rational(1, 9))
c.exact('LAB2 classical beta', sp.Rational(5 - 1, 5 + 1)**2, sp.Rational(4, 9))
c.true('LAB2 repeated root 2/3 at curvature 1',
       lab_roots(sp.Rational(1, 9), sp.Rational(4, 9), 1) == {sp.Rational(2, 3): 2})
c.true('LAB2 repeated root -2/3 at curvature 25',
       lab_roots(sp.Rational(1, 9), sp.Rational(4, 9), 25) == {-sp.Rational(2, 3): 2})
lab_cplx = list(lab_roots(sp.Rational(1, 5), sp.Rational(7, 10), 1))
c.true('LAB2 first experiment has complex roots', len(lab_cplx) == 2 and all(not lab_z.is_real for lab_z in lab_cplx))
c.close('LAB2 their size', [abs(complex(lab_z)) for lab_z in lab_cplx], [np.sqrt(0.7)] * 2)
c.close('LAB2 size 0.837', np.sqrt(0.7), 0.837, 1e-3)
c.true('LAB2 momentum slower than plain in the long run there', np.sqrt(0.7) > 0.8)
c.close('LAB2 pure rate would give 23 steps', np.ceil(np.log(1e4) / np.log(1.5)), 23)
c.true('LAB2 eta = 1/9 without momentum diverges', abs(1 - 25 / 9) > 1)
lab_seq = [sp.Integer(4), sp.Integer(4) - sp.Rational(1, 5) * 4]
for lab_t in range(7):
    lab_seq.append(sp.Rational(3, 2) * lab_seq[-1] - sp.Rational(7, 10) * lab_seq[-2])
c.close('LAB2 momentum sequence', [float(lab_s) for lab_s in lab_seq],
        [4, 3.2, 2, 0.76, -0.26, -0.92, -1.20, -1.16, -0.89], 6e-3)
c.close('LAB2 plain sequence', [4 * 0.8**lab_t for lab_t in range(9)],
        [4, 3.2, 2.56, 2.05, 1.64, 1.31, 1.05, 0.84, 0.67], 6e-3)


def lab_count(lab_eta, lab_beta):
    """First step from which the error stays below 1e-4 of the start, by powers of the companion matrices."""
    lab_Ms = [np.array([[1 + lab_beta - lab_eta * lab_l, -lab_beta], [1.0, 0.0]]) for lab_l in (1, 25)]
    lab_zs = [np.array([1 - lab_eta * lab_l, 1.0]) for lab_l in (1, 25)]   # (theta_1, theta_0)
    lab_big = [0]
    for lab_n in range(1, 400):
        if np.hypot(lab_zs[0][0], lab_zs[1][0]) >= 1e-4 * np.sqrt(2):
            lab_big.append(lab_n)
        lab_zs = [lab_M @ lab_z for lab_M, lab_z in zip(lab_Ms, lab_zs)]
    return lab_big[-1] + 1


c.true('LAB2 step counts', [lab_count(1 / 13, 0), lab_count(1 / 9, 4 / 9), lab_count(1 / 9, 0.9)] == [116, 32, 178])

# ---- Lab 3: unbiasedness, variance, the Adam steps
lab_g = [sp.Integer((2 * lab_x - lab_y) * lab_x) for lab_x, lab_y in ((1, 3), (2, 3), (3, 10), (4, 9))]
c.exact('LAB3 sample gradients', sp.Matrix(lab_g), sp.Matrix([-1, 2, -12, -4]))
lab_mean = sum(lab_g) / 4
lab_var = sum((lab_v - lab_mean)**2 for lab_v in lab_g) / 4
c.exact('LAB3 full gradient', lab_mean, -sp.Rational(15, 4))
for lab_b in (1, 2, 4):
    lab_batches = [sum(lab_t) / lab_b for lab_t in itertools.product(lab_g, repeat=lab_b)]
    lab_bm = sum(lab_batches) / len(lab_batches)
    c.exact('LAB3 unbiased, b = %d' % lab_b, lab_bm, lab_mean)
    c.exact('LAB3 variance over b, b = %d' % lab_b,
            sum((lab_v - lab_bm)**2 for lab_v in lab_batches) / len(lab_batches), lab_var / lab_b)
lab_s, lab_b1, lab_b2 = sp.symbols('lab_s'), sp.Rational(4, 5), sp.Rational(99, 100)
c.exact('LAB3 corrected first moment is g', (1 - lab_b1) * lab_s / (1 - lab_b1), lab_s)
c.exact('LAB3 corrected second moment is g^2', (1 - lab_b2) * lab_s**2 / (1 - lab_b2), lab_s**2)


def lab_adam(lab_c, lab_eps):
    lab_m, lab_v, lab_out = 0.0, 0.0, []
    for lab_t, lab_gt in enumerate((lab_c * -3.75, lab_c * 2.0), 1):
        lab_m, lab_v = 0.8 * lab_m + 0.2 * lab_gt, 0.99 * lab_v + 0.01 * lab_gt**2
        lab_out.append(-0.05 * (lab_m / (1 - 0.8**lab_t)) / (np.sqrt(lab_v / (1 - 0.99**lab_t)) + lab_eps))
    return lab_out


for lab_c in (1e-3, 1.0, 1e3):
    c.close('LAB3 Adam steps unchanged for c = %g' % lab_c, lab_adam(lab_c, 1e-8), [0.05, 0.009256], 2e-5)
    c.close('LAB3 exact scale invariance when epsilon = 0, c = %g' % lab_c, lab_adam(lab_c, 0), lab_adam(1.0, 0))
c.close('LAB3 first step formula at c = 1e-10', lab_adam(1e-10, 1e-8)[0], 0.05 * 3.75e-10 / (3.75e-10 + 1e-8))
c.true('LAB3 gradient below epsilon at c = 1e-10', 3.75e-10 < 1e-8)

# ---- Lab 4: exact bias, variance, MSE, best factor
lab_c_, lab_mu, lab_sig, lab_nn = sp.symbols('lab_c_ lab_mu lab_sig lab_nn', positive=True)
lab_mse = (lab_c_ - 1)**2 * lab_mu**2 + lab_c_**2 * lab_sig**2 / lab_nn
c.exact('LAB4 best factor formula', sp.solve(sp.diff(lab_mse, lab_c_), lab_c_)[0],
        lab_mu**2 / (lab_mu**2 + lab_sig**2 / lab_nn))
lab_at = {lab_mu: sp.Rational(3, 2), lab_sig: 3, lab_nn: 6}
c.exact('LAB4 best factor', (lab_mu**2 / (lab_mu**2 + lab_sig**2 / lab_nn)).subs(lab_at), sp.Rational(3, 5))
c.exact('LAB4 exact MSE at c = 1, 0.75, 0.6, 0.2, 0',
        sp.Matrix([lab_mse.subs(lab_at).subs(lab_c_, sp.Rational(lab_v, 20)) for lab_v in (20, 15, 12, 4, 0)]),
        sp.Matrix([sp.Rational(3, 2), sp.Rational(63, 64), sp.Rational(9, 10), sp.Rational(3, 2), sp.Rational(9, 4)]))
c.exact('LAB4 MSE with c = 0.6 when mu = 6',
        lab_mse.subs({lab_mu: 6, lab_sig: 3, lab_nn: 6, lab_c_: sp.Rational(3, 5)}), sp.Rational(63, 10))
lab_rows = re.findall(r'bias\s+(\S+) \(\s*(\S+)\)\s+variance (\S+) \((\S+)\)\s+MSE (\S+) \((\S+)\)', lab_outs[3])
c.true('LAB4 simulation within 0.005 of exact', len(lab_rows) == 5 and all(
    abs(float(lab_row[lab_i]) - float(lab_row[lab_i + 1])) <= 0.005 + 1e-9 for lab_row in lab_rows for lab_i in (0, 2, 4)))

# ---- Lab 5: lasso by an independent method (coordinate descent), ridge, optimality
lab_rng = np.random.default_rng(3)
lab_A = lab_rng.standard_normal((30, 6))
lab_true = np.array([4.0, 0.0, 0.0, -3.0, 0.0, 0.0])
lab_y = lab_A @ lab_true + lab_rng.standard_normal(30)
lab_w = np.zeros(6)
for lab_sweep in range(500):
    for lab_j in range(6):
        lab_rest = lab_y - lab_A @ lab_w + lab_A[:, lab_j] * lab_w[lab_j]
        lab_z = lab_A[:, lab_j] @ lab_rest
        lab_w[lab_j] = np.sign(lab_z) * max(abs(lab_z) - 10.0, 0) / (lab_A[:, lab_j] @ lab_A[:, lab_j])
c.close('LAB5 lasso solution', lab_w, [3.794, 0, 0, -2.656, 0, 0], 2e-4)
lab_slope = lab_A.T @ (lab_y - lab_A @ lab_w) / 10.0
c.close('LAB5 slope over lambda where w is not zero', lab_slope[[0, 3]], [1, -1])
c.true('LAB5 slope below lambda where w is zero', np.abs(lab_slope[[1, 2, 4, 5]]).max() < 1)
c.close('LAB5 printed slopes', lab_slope, [1.000, 0.009, 0.081, -1.000, 0.212, 0.702], 6e-4)
lab_ridge = np.linalg.lstsq(np.vstack([lab_A, np.sqrt(10.0) * np.eye(6)]),
                            np.concatenate([lab_y, np.zeros(6)]), rcond=None)[0]
c.close('LAB5 ridge solution', lab_ridge, [3.115, -0.089, 0.069, -2.376, 0.092, 0.288], 6e-4)
c.true('LAB5 ridge has no zeros', np.abs(lab_ridge).min() > 0.05)
c.true('LAB5 lasso shrinks the two true coefficients', abs(lab_w[0]) < 4 and abs(lab_w[3]) < 3)

# ---- Lab 6: exact KKT solution by trying every active set
lab_Q = sp.Matrix([[4, 1, 0], [1, 3, 1], [0, 1, 2]])
lab_a = sp.Matrix([sp.Rational(9, 5), -sp.Rational(2, 5), sp.Rational(3, 5)])
c.true('LAB6 eigenvalues', set(lab_Q.eigenvals()) == {3, 3 - sp.sqrt(3), 3 + sp.sqrt(3)})
c.true('LAB6 step 1/5 below 1/(largest eigenvalue)', 0.2 < 1 / (3 + np.sqrt(3)))


def lab_f(lab_u):
    return (sp.Rational(1, 2) * (lab_u - lab_a).T * lab_Q * (lab_u - lab_a))[0]


def lab_kkt(lab_top):
    """All points that satisfy the KKT conditions for 0 <= w <= top."""
    lab_found = []
    for lab_state in itertools.product(('low', 'free', 'up'), repeat=3):
        lab_syms = sp.symbols('lab_w0:3')
        lab_u = sp.Matrix([0 if lab_s_ == 'low' else lab_top[lab_i] if lab_s_ == 'up' else lab_syms[lab_i]
                           for lab_i, lab_s_ in enumerate(lab_state)])
        lab_grad = lab_Q * (lab_u - lab_a)
        lab_eqs = [lab_grad[lab_i] for lab_i in range(3) if lab_state[lab_i] == 'free']
        if lab_eqs:
            lab_sol = sp.solve(lab_eqs, [lab_syms[lab_i] for lab_i in range(3) if lab_state[lab_i] == 'free'], dict=True)[0]
            lab_u, lab_grad = lab_u.subs(lab_sol), lab_grad.subs(lab_sol)
        if all(0 <= lab_u[lab_i] <= lab_top[lab_i] for lab_i in range(3)) and all(
                (lab_state[lab_i] != 'low' or lab_grad[lab_i] >= 0) and (lab_state[lab_i] != 'up' or lab_grad[lab_i] <= 0)
                for lab_i in range(3)):
            lab_found.append((lab_u, lab_grad))
    return lab_found


lab_sols = lab_kkt([1, 1, 1])
c.true('LAB6 one KKT point', len(lab_sols) == 1)
lab_star, lab_gstar = lab_sols[0]
c.exact('LAB6 minimiser', lab_star, sp.Matrix([1, 0, sp.Rational(2, 5)]))
c.exact('LAB6 gradient: multipliers 2.8 and 0.2', lab_gstar, sp.Matrix([-sp.Rational(14, 5), sp.Rational(1, 5), 0]))
lab_clip = sp.Matrix([1, 0, sp.Rational(3, 5)])
c.exact('LAB6 f at the minimiser and at clipped a', sp.Matrix([lab_f(lab_star), lab_f(lab_clip)]),
        sp.Matrix([sp.Rational(29, 25), sp.Rational(6, 5)]))
lab_wide = lab_kkt([sp.Rational(101, 100), 1, 1])[0][0]
lab_change = lab_f(lab_wide) - lab_f(lab_star)
c.exact('LAB6 change in f when the bound is raised', lab_change, -sp.Rational(278, 10000))
c.exact('LAB6 gap is the second-order term', lab_change - (-sp.Rational(14, 5) / 100),
        sp.Rational(1, 2) * 4 * sp.Rational(1, 100)**2)


# ==== Day 6 checkpoint and teaching guide ====
# ---- plan-block Check line (verified, not new material)
d6_A = sp.diag(1, 2); d6_b = sp.Matrix([1, 0]); d6_x = sp.Matrix([0, 1])


def d6_loss(d6_M, d6_v, d6_u):
    return ((d6_M * d6_u - d6_v).T * (d6_M * d6_u - d6_v))[0] / 2


d6_res = d6_A * d6_x - d6_b
d6_g = d6_A.T * d6_res
d6_x1 = d6_x - R(1, 4) * d6_g
c.exact('D6 (a) Ax, residual, gradient', sp.Matrix.vstack(d6_A * d6_x, d6_res, d6_g), sp.Matrix([0, 2, -1, 2, -1, 4]))
c.exact('D6 (a) new point', d6_x1, sp.Matrix([R(1, 4), 0]))
c.exact('D6 (a) loss before and after', sp.Matrix([d6_loss(d6_A, d6_b, d6_x), d6_loss(d6_A, d6_b, d6_x1)]), sp.Matrix([R(5, 2), R(9, 32)]))
c.exact('D6 (a) Hessian', d6_A.T * d6_A, sp.diag(1, 4))
c.exact('D6 (a) minimiser', (d6_A.T * d6_A).inv() * d6_A.T * d6_b, sp.Matrix([1, 0]))
c.exact('D6 (a) error factors', sp.eye(2) - R(1, 4) * d6_A.T * d6_A, sp.diag(R(3, 4), 0))
c.true('D6 (a) step equals 1/lambda_max, inside 2/lambda_max', R(1, 4) == R(1, max((d6_A.T * d6_A).eigenvals())) < R(1, 2))
d6_gs = np.array([[2.0, 0.0], [0.0, 4.0]]); d6_th = np.array([1.0, 1.0])
c.close('D6 (b) mean and update', [d6_gs.mean(0), d6_th - 0.1 * d6_gs.mean(0)], [[1, 2], [0.9, 0.8]])
c.close('D6 (b) single-sample updates', d6_th - 0.1 * d6_gs, [[0.8, 1], [1, 0.6]])
c.close('D6 (b) average of the single updates', (d6_th - 0.1 * d6_gs).mean(0), [0.9, 0.8])
c.close('D6 (b) variance', np.sum((d6_gs - d6_gs.mean(0))**2, 1).mean(), 5)
d6_p, d6_q, d6_l, d6_cc = sp.symbols('d6_p d6_q d6_l d6_cc', real=True)
d6_sol = sp.solve([2 * d6_p - d6_l, 2 * d6_q - d6_l, d6_p + d6_q - d6_cc], [d6_p, d6_q, d6_l], dict=True)[0]
c.exact('D6 (c) solution', sp.Matrix([d6_sol[d6_p], d6_sol[d6_q], d6_sol[d6_l]]).subs(d6_cc, 1), sp.Matrix([R(1, 2), R(1, 2), 1]))
d6_min = d6_sol[d6_p]**2 + d6_sol[d6_q]**2
c.exact('D6 (c) minimum as a function of c', d6_min, d6_cc**2 / 2)
c.exact('D6 (c) value and price at 1', sp.Matrix([d6_min.subs(d6_cc, 1), sp.diff(d6_min, d6_cc).subs(d6_cc, 1)]), sp.Matrix([R(1, 2), 1]))
c.exact('D6 (c) substitution', sp.diff(d6_p**2 + (1 - d6_p)**2, d6_p), 4 * d6_p - 2)
c.close('D6 (d) values', d4_soft(np.array([2.5, -0.4]), 1.0), [1.5, 0])
c.close('D6 (d) one-sided slopes at 0', [0.4 + 1, 0.4 - 1], [1.4, -0.6])
c.close('D6 (d) l2 comparison', np.array([2.5, -0.4]) / 2, [1.25, -0.2])
c.close('D6 (d) wrong answers quoted', [-0.4 + 1, -0.4 - 1], [0.6, -1.4])
# ---- marks and thresholds
d6_marks = [8, 4, 4, 4]
c.true('D6 marks: total 20, secure 6 3 3 3, half 4 2 2 2, pass 15 of 20',
       sum(d6_marks) == 20 and [3 * d6_m // 4 for d6_m in d6_marks] == [6, 3, 3, 3]
       and [d6_m // 2 for d6_m in d6_marks] == [4, 2, 2, 2] and 15 * 4 == 3 * 20)
# ---- retry problems
d6_A2 = sp.diag(3, 1); d6_b2 = sp.Matrix([3, 2]); d6_z = sp.zeros(2, 1)
d6_g2 = d6_A2.T * (d6_A2 * d6_z - d6_b2)
d6_z1 = d6_z - d6_g2 / 10
c.exact('D6 retry (a) gradient and point', sp.Matrix.vstack(d6_g2, d6_z1), sp.Matrix([-9, -2, R(9, 10), R(1, 5)]))
c.exact('D6 retry (a) losses', sp.Matrix([d6_loss(d6_A2, d6_b2, d6_z), d6_loss(d6_A2, d6_b2, d6_z1)]), sp.Matrix([R(13, 2), R(1665, 1000)]))
d6_gs2 = np.array([[4.0, -2.0], [0.0, 6.0]])
c.close('D6 retry (b)', [d6_gs2.mean(0), np.array([2.0, 0.0]) - 0.5 * d6_gs2.mean(0)], [[2, 2], [1, -1]])
d6_sol = sp.solve([2 * d6_p - 3 * d6_l, 2 * d6_q - d6_l, 3 * d6_p + d6_q - 10], [d6_p, d6_q, d6_l], dict=True)[0]
c.exact('D6 retry (c)', sp.Matrix([d6_sol[d6_p], d6_sol[d6_q], d6_sol[d6_l]]), sp.Matrix([3, 1, 2]))
c.close('D6 retry (d)', d4_soft(np.array([-5.0, 1.5, 2.7]), 2.0), [-3, 0, 0.7])

# ---- bridge problem
d6_B = sp.Matrix([[2, 1], [1, 2], [1, -1]]); d6_y = sp.Matrix([6, 6, 3])
d6_H = d6_B.T * d6_B; d6_rhs = d6_B.T * d6_y; d6_w = d6_H.inv() * d6_rhs
c.exact('D6 bridge H', d6_H, sp.Matrix([[6, 3], [3, 6]]))
c.exact('D6 bridge right side and minimiser', sp.Matrix.vstack(d6_rhs, d6_w), sp.Matrix([21, 15, 3, 1]))
c.exact('D6 bridge residual', d6_y - d6_B * d6_w, sp.Matrix([-1, 1, 1]))
c.exact('D6 bridge residual is orthogonal', d6_B.T * (d6_y - d6_B * d6_w), sp.zeros(2, 1))
c.exact('D6 bridge eigenvectors', sp.Matrix.hstack(d6_H * sp.Matrix([1, 1]), d6_H * sp.Matrix([1, -1])), sp.Matrix([[9, 3], [9, -3]]))
c.close('D6 bridge singular values and condition numbers',
        [np.linalg.svd(np.array(d6_B, dtype=float), compute_uv=False), [np.sqrt(3)**2, 3]], [[3, np.sqrt(3)], [3, 3]])
d6_M = sp.eye(2) - d6_H / 6
c.exact('D6 bridge step matrix', d6_M, sp.Matrix([[0, -R(1, 2)], [-R(1, 2), 0]]))
c.exact('D6 bridge initial error', -d6_w, -2 * sp.Matrix([1, 1]) - sp.Matrix([1, -1]))
d6_e = -d6_w
for d6_k in range(12):
    d6_form = -2 * (-R(1, 2))**d6_k * sp.Matrix([1, 1]) - R(1, 2)**d6_k * sp.Matrix([1, -1])
    c.exact('D6 bridge e_%d' % d6_k, d6_e, d6_form)
    c.exact('D6 bridge |e_%d|^2' % d6_k, (d6_e.T * d6_e)[0], R(10, 4**d6_k))
    d6_e = d6_M * d6_e
c.exact('D6 bridge w1 and w2', sp.Matrix.vstack(d6_w + d6_M * (-d6_w), d6_w + d6_M**2 * (-d6_w)),
        sp.Matrix([R(7, 2), R(5, 2), R(9, 4), R(3, 4)]))
c.true('D6 bridge 9 steps', 2**8 < 500 <= 2**9)
c.close('D6 bridge exact-flow factors', [np.exp(-9 / 6), np.exp(-3 / 6)], [0.223, 0.607], 2e-3)
d6_Hf = np.array(d6_H, dtype=float); d6_ev, d6_Q = np.linalg.eigh(d6_Hf)
c.close('D6 bridge sampled flow factors', d6_Q @ np.diag(np.exp(-d6_ev / 6)) @ d6_Q.T @ d6_Q, d6_Q @ np.diag(np.exp(-d6_ev / 6)))
c.exact('D6 bridge ridge minimiser', (d6_H + 3 * sp.eye(2)).inv() * d6_rhs, sp.Matrix([2, 1]))
c.true('D6 bridge ridge eigenvalues', sorted((d6_H + 3 * sp.eye(2)).eigenvals()) == [6, 12])
c.exact('D6 bridge ridge best step and rate', sp.Matrix([R(2, 6 + 12), R(12 - 6, 12 + 6), R(9 - 3, 9 + 3)]), sp.Matrix([R(1, 9), R(1, 3), R(1, 2)]))

# ---- cumulative review
c.close('D6 R1 velocity', [sum(0.7**d6_s for d6_s in range(8)), (1 - 0.7**8) / 0.3], [3.141, 3.141], 1e-3)
c.close('D6 R1 steps formula', np.log(100) / np.log(1 / 0.7), 12.9, 1e-3)
c.true('D6 R1 13 steps', 0.7**12 > 0.01 > 0.7**13)
d6_u = np.array([3.0, 0.0, -4.0, 0.0]); d6_su = d4_soft(d6_u, 3.5)
c.close('D6 R2 norms of u', [np.count_nonzero(d6_u), np.abs(d6_u).sum(), np.linalg.norm(d6_u)], [2, 7, 5])
c.close('D6 R2 thresholded', d6_su, [0, 0, -0.5, 0])
c.close('D6 R2 norms after', [np.count_nonzero(d6_su), np.abs(d6_su).sum(), np.linalg.norm(d6_su)], [1, 0.5, 0.5])
d6_a = sp.Matrix([1, 2]); d6_bv = sp.Matrix([4, 3])
d6_pr = d6_a.dot(d6_bv) / d6_a.dot(d6_a) * d6_a
c.exact('D6 R3 projection and error', sp.Matrix.vstack(d6_pr, d6_bv - d6_pr), sp.Matrix([2, 4, 2, -1]))
d6_sol = sp.solve([d6_p - 4 - 2 * d6_l, d6_q - 3 + d6_l, 2 * d6_p - d6_q], [d6_p, d6_q, d6_l], dict=True)[0]
c.exact('D6 R3 multiplier route', sp.Matrix([d6_sol[d6_p], d6_sol[d6_q], d6_sol[d6_l]]), sp.Matrix([2, 4, -1]))
c.close('D6 R4 eigenvalues, kappa, step, rate', [10**2, 0.5**2, 10**2 / 0.5**2, 2 / 100.25, 399 / 401],
        [100, 0.25, 400, 0.01995, (400 - 1) / (400 + 1)], 1e-4)
c.close('D6 R4 steps formula', np.log(10) / np.log(401 / 399), 460.5, 1e-4)
c.true('D6 R4 461 steps', (399 / 401)**460 > 0.1 > (399 / 401)**461)
c.close('D6 R5 difference', np.exp(-0.2) - 0.8, 0.0187, 3e-3)
c.true('D6 R5 inside the bound', 0 < np.exp(-0.2) - 0.8 <= 0.02 and np.isclose(0.5 * 0.2**2, 0.02))
c.exact('D6 R6 Hessian', sp.hessian(x**4 + y**2, (x, y)), sp.diag(12 * x**2, 2))
d6_X = np.array([[1.0, 2.0], [3.0, 0.0]]); d6_r = d6_X @ np.array([1.0, 1.0]) - np.array([2.0, 4.0])
c.close('D6 R7 residuals', d6_r, [1, -1])
c.close('D6 R7 sample gradients and mean', [d6_X * d6_r[:, None], [(d6_X * d6_r[:, None]).mean(0), d6_X.T @ d6_r / 2]],
        [[[1, 2], [-3, 0]], [[-1, 1], [-1, 1]]])
d6_seq = [R(4), R(3)]
for d6_k in range(6):
    d6_seq.append(d6_seq[-1] - d6_seq[-2] / 4)
c.exact('D6 R8 closed form', sp.Matrix(d6_seq), sp.Matrix([R(4 + 2 * d6_k, 2**d6_k) for d6_k in range(8)]))
c.exact('D6 R8 x2', d6_seq[2], 2)
c.close('D6 R8 momentum end of window', [(1 + 0.25 - 0.25), 0.25], [1, 0.25])

# ---- teaching guide: prerequisite check
d6_f = 3 * x**2 + 2 * x * y + y**2
c.exact('TG Q1 gradient', grad2(d6_f), sp.Matrix([6 * x + 2 * y, 2 * x + 2 * y]))
c.exact('TG Q1 Hessian', sp.hessian(d6_f, (x, y)), sp.Matrix([[6, 2], [2, 2]]))
d6_P = sp.Matrix([[3, 1], [1, 3]])
c.exact('TG Q2 eigenpairs', sp.Matrix.hstack(d6_P * sp.Matrix([1, 1]), d6_P * sp.Matrix([1, -1])), sp.Matrix([[4, 2], [4, -2]]))
c.true('TG Q3', abs((-0.7)**50) < 1e-7 and 1.2**50 > 1e3)
d6_a3 = sp.Matrix([1, 2, 2]); d6_b3 = sp.Matrix([3, 0, 3])
c.exact('TG Q4', d6_a3.dot(d6_b3) / d6_a3.dot(d6_a3), 1)
c.close('TG Q5 mean and variance', [np.mean([1, 5]), np.var([1, 5])], [3, 4])
# ---- teaching guide: exit tickets and assessment
c.exact('TG day 1 ticket', sp.Matrix([R(2, 3), R(2, 1 + 3), R(3 - 1, 3 + 1)]), sp.Matrix([R(2, 3), R(1, 2), R(1, 2)]))
c.close('TG day 2 ticket', [d6_vel for d6_vel, d6_par in momentum([5, -3], 0.8, 0.1, 0.0)], [5, 1])
c.close('TG day 3 ticket', [12 / 4, adam_steps([-7], eta=0.01)[0][4]], [3, 0.01])
c.close('TG day 4 ticket soft-threshold', d4_soft(np.array([-2.0, 0.3]), 0.5), [-1.5, 0])
c.close('TG day 4 ticket ridge', d4_argmin(lambda g: 0.5 * (g - 3)**2 + g**2), 1, 1e-6)
c.close('TG day 5 ticket', [d4_argmin(lambda g: (g + 2)**2, 0, 10), 2 * (0 + 2)], [0, 4])
c.close('TG misconception step count', [np.ceil(20.6), 1 / (1 - 0.9)], [21, 10])


# ==== Reference sheet ====
# ---- every numbered block of Days 1 to 5 is on the sheet, with the same kind, number and name, in order
ref_week = os.path.dirname(lab_path)
ref_days = []
for ref_day in range(1, 6):
    ref_name = [ref_f for ref_f in sorted(os.listdir(ref_week)) if ref_f.startswith('day-%d-' % ref_day)][0]
    with open(os.path.join(ref_week, ref_name), encoding='utf8') as ref_file:
        ref_days += [(ref_kind, ref_num, ref_title, str(ref_day)) for ref_kind, ref_num, ref_title in re.findall(
            r'^> \*\*(Definition|Theorem|Proposition|Lemma|Corollary) 11\.(\d+) \((.*?)\)\.\*\*', ref_file.read(), flags=re.M)]
with open(os.path.join(ref_week, 'reference.md'), encoding='utf8') as ref_file:
    ref_text = ref_file.read()
ref_items = re.findall(r'^- \*\*(Definition|Theorem|Proposition|Lemma|Corollary) 11\.(\d+) \((.*?)\)\*\*, Day (\d)', ref_text, flags=re.M)
c.true('REF the day pages number 11.1 to 11.46 in order', [int(ref_i[1]) for ref_i in ref_days] == list(range(1, 47)))
c.true('REF sheet lists all 46 items', len(ref_items) == 46)
for ref_item in ref_days:
    c.true('REF %s 11.%s (%s), Day %s' % ref_item, ref_item in ref_items)
for ref_kind in ('Definition', 'other'):
    ref_nums = [int(ref_i[1]) for ref_i in ref_items if (ref_i[0] == 'Definition') == (ref_kind == 'Definition')]
    c.true('REF %s entries are in increasing order' % ref_kind, ref_nums == sorted(ref_nums))
# ---- numbers quoted on the sheet
c.close('REF pitfall: factor -0.8 converges', abs((-0.8)**100), 0, 1e-9)
c.close('REF pitfall: root size and plain factor', [modulus(0.6, 0.6).max(), abs(1 - 0.6)], [0.775, 0.4], 1e-3)
c.close('REF pitfall: uncorrected first Adam step ratio', (1 - 0.9) / np.sqrt(1 - 0.999), 3.16, 1e-3)
c.close('REF Adam at step 1', adam_steps([3.0])[0][:4], [0.3, 0.009, 3, 9])


c.done()
