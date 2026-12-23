"""Verification for Week 7. Every number in the new lesson material is recomputed here.

Closed forms are checked by sympy (substituting into the equation) and against numerical integration
with scipy. Stability claims are checked by computing eigenvalues or by iterating the recurrence.
"""
import numpy as np, sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from _check import Checker
c = Checker(7)
R = sp.Rational


def E(label, got, want):
    """Exact comparison; lists are compared as column vectors."""
    g = sp.Matrix(got) if isinstance(got, (list, tuple)) else got
    w = sp.Matrix(want) if isinstance(want, (list, tuple)) else want
    c.exact(label, g, w)
t = sp.symbols('t', real=True)


def ivp(A, x0, T, rtol=1e-11, atol=1e-13):
    """Numerical solution of x' = A x at time T (independent of the closed forms)."""
    A = np.array(A, dtype=float)
    return solve_ivp(lambda s, y: A @ y, [0, T], np.array(x0, dtype=float), rtol=rtol, atol=atol).y[:, -1]


def residual(sol, b, cc):
    return sp.simplify(sol.diff(t, 2) + b * sol.diff(t) + cc * sol)


# =================================================================== Day 1
# Plan-block Check lines (verified, not new material)
E('D1 plan (a) halving time', sp.log(2) / 3, sp.log(2) / 3)
c.close('D1 plan (a) halving time value', float(sp.log(2) / 3), 0.231, 1e-3)
f = lambda x: x * (1 - x)
E('D1 plan (b) slopes of x(1-x) at 0 and 1', [sp.diff(sp.Symbol('x') * (1 - sp.Symbol('x')), sp.Symbol('x')).subs(sp.Symbol('x'), v) for v in (0, 1)], [1, -1])
c.close('D1 plan (c) eigenvalues', sorted(np.linalg.eigvals([[0, 1], [-2, -3]]).real), [-2, -1])
c.close('D1 plan (d) roots', sorted(np.roots([1, 2, 5]), key=lambda z: z.imag), [-1 - 2j, -1 + 2j])

# Section 2: x' = a x
x = 8 * sp.exp(R(-1, 2) * t)
E('D1 ex1 solves x\'=-0.5x', x.diff(t) - R(-1, 2) * x, 0)
E('D1 ex1 halving time', sp.log(2) / R(1, 2), 2 * sp.log(2))
c.close('D1 ex1 halving time value', float(2 * sp.log(2)), 1.386, 1e-3)
c.close('D1 ex1 value at halving time', float(x.subs(t, 2 * sp.log(2))), 4.0)
c.close('D1 ex1 numeric', ivp([[-0.5]], [8], 2 * np.log(2))[0], 4.0, 1e-8)
c.close('D1 ex1 doubling time of x\'=0.4x', np.log(2) / 0.4, 1.733, 1e-3)
x = 3 * (1 - sp.exp(-2 * t))
E('D1 ex2 solves x\'=-2x+6', x.diff(t) - (-2 * x + 6), 0)
E('D1 ex2 start', x.subs(t, 0), 0)
E('D1 ex2 derivative', x.diff(t), 6 * sp.exp(-2 * t))
# x' = a x + b numerically: x(t) = x* + (x0 - x*) e^{at}
sol = solve_ivp(lambda s, y: -2 * y + 6, [0, 1.3], [0.0], rtol=1e-11, atol=1e-13).y[0, -1]
c.close('D1 ex2 numeric', sol, 3 * (1 - np.exp(-2.6)), 1e-8)

# Section 3: x' = x(2-x)(x+1)
X = sp.symbols('X')
F = X * (2 - X) * (X + 1)
E('D1 ex3 expanded form', sp.expand(F), -X**3 + X**2 + 2 * X)
E('D1 ex3 roots', sorted(sp.solve(F, X)), [-1, 0, 2])
Fp = sp.diff(F, X)
E('D1 ex3 derivative', Fp, -3 * X**2 + 2 * X + 2)
E('D1 ex3 slopes', [Fp.subs(X, v) for v in (-1, 0, 2)], [-3, 2, -6])
fn = lambda s, y: y * (2 - y) * (y + 1)
for x0, lim in [(0.1, 2), (1.5, 2), (2.6, 2), (-0.1, -1), (-1.5, -1), (-0.6, -1)]:
    c.close('D1 ex3 solution from %g tends to %g' % (x0, lim), solve_ivp(fn, [0, 30], [x0], rtol=1e-10, atol=1e-12).y[0, -1], lim, 1e-6)
c.true('D1 ex3 sign of f on (0,2), (2,inf), (-1,0)', F.subs(X, 1) > 0 and F.subs(X, 3) < 0 and F.subs(X, R(-1, 2)) < 0)
# f' = 0 cases
c.true('D1 x\'=-x^3 decays slowly to 0', solve_ivp(lambda s, y: -y**3, [0, 1e4], [1.0], rtol=1e-10, atol=1e-12).y[0, -1] < 0.01)
c.true('D1 x\'=x^3 leaves 0', solve_ivp(lambda s, y: y**3, [0, 1.9], [0.5], rtol=1e-10, atol=1e-12).y[0, -1] > 0.5)
E('D1 slopes at 0 of -x^3 and x^3', [sp.diff(-X**3, X).subs(X, 0), sp.diff(X**3, X).subs(X, 0)], [0, 0])

# Section 4: second order
x = R(5, 3) * sp.exp(-2 * t) - R(2, 3) * sp.exp(-5 * t)
E('D1 ex4 residual', residual(x, 7, 10), 0)
E('D1 ex4 x(0), x\'(0)', [x.subs(t, 0), x.diff(t).subs(t, 0)], [1, 0])
E('D1 ex4 roots', sorted(sp.solve(X**2 + 7 * X + 10, X)), [-5, -2])
M = [[0, 1], [-10, -7]]
for T in (0.4, 1.1):
    c.close('D1 ex4 numeric at %g' % T, ivp(M, [1, 0], T), [float(x.subs(t, T)), float(x.diff(t).subs(t, T))], 1e-8)
x = sp.exp(-2 * t) * (sp.cos(3 * t) + R(2, 3) * sp.sin(3 * t))
E('D1 ex5 residual', residual(x, 4, 13), 0)
E('D1 ex5 x(0), x\'(0)', [x.subs(t, 0), x.diff(t).subs(t, 0)], [1, 0])
E('D1 ex5 roots', sorted(sp.solve(X**2 + 4 * X + 13, X), key=sp.im), [-2 - 3 * sp.I, -2 + 3 * sp.I])
c.close('D1 ex5 period', 2 * np.pi / 3, 2.094, 1e-3)
E('D1 ex5 amplitude', sp.sqrt(1 + R(4, 9)), sp.sqrt(13) / 3)
M = [[0, 1], [-13, -4]]
for T in (0.3, 1.0, 2.2):
    c.close('D1 ex5 numeric at %g' % T, ivp(M, [1, 0], T), [float(x.subs(t, T)), float(x.diff(t).subs(t, T))], 1e-8)
# the oscillation lies inside the envelope
tt = np.linspace(0, 4, 2000)
xn = np.exp(-2 * tt) * (np.cos(3 * tt) + 2 / 3 * np.sin(3 * tt))
c.true('D1 ex5 inside envelope', (np.abs(xn) <= np.sqrt(13) / 3 * np.exp(-2 * tt) + 1e-12).all())
# undamped
w = sp.symbols('w', positive=True)
E('D1 undamped x\'\'+w^2 x residual', sp.simplify((sp.cos(w * t)).diff(t, 2) + w**2 * sp.cos(w * t)), 0)
# repeated root, general proof
b_, r0 = sp.symbols('b r0')
xr = t * sp.exp(r0 * t)
E('D1 repeated root substitution', sp.simplify((xr.diff(t, 2) + (-2 * r0) * xr.diff(t) + r0**2 * xr) / sp.exp(r0 * t)), 0)
E('D1 repeated root x\'', sp.simplify(xr.diff(t) / sp.exp(r0 * t)), 1 + r0 * t)
E('D1 repeated root x\'\'', sp.simplify(xr.diff(t, 2) / sp.exp(r0 * t)), 2 * r0 + r0**2 * t)
x = (1 + 3 * t) * sp.exp(-3 * t)
E('D1 ex6 residual', residual(x, 6, 9), 0)
E('D1 ex6 start', [x.subs(t, 0), x.diff(t).subs(t, 0)], [1, 0])
E('D1 ex6 root', sp.factor(X**2 + 6 * X + 9), (X + 3)**2)
for T in (0.5, 1.5):
    c.close('D1 ex6 numeric at %g' % T, ivp([[0, 1], [-9, -6]], [1, 0], T), [float(x.subs(t, T)), float(x.diff(t).subs(t, T))], 1e-8)

# Section 5: state form
bb, cc, lam = sp.symbols('b c lam')
Mc = sp.Matrix([[0, 1], [-cc, -bb]])
E('D1 companion char poly', (Mc - lam * sp.eye(2)).det(), lam**2 + bb * lam + cc)
E('D1 companion eigenvector (1, lam)', sp.simplify((Mc * sp.Matrix([1, lam]) - lam * sp.Matrix([1, lam])).subs(cc, -lam**2 - bb * lam)), sp.zeros(2, 1))
M4 = sp.Matrix([[0, 1], [-10, -7]])
E('D1 ex4 M trace', M4.trace(), -7); E('D1 ex4 M det', M4.det(), 10)
E('D1 ex4 M eigenvalues', sorted(M4.eigenvals().keys()), [-5, -2])
E('D1 ex4 M (1,-2)', M4 * sp.Matrix([1, -2]), sp.Matrix([-2, 4]))
E('D1 ex4 M (1,-5)', M4 * sp.Matrix([1, -5]), -5 * sp.Matrix([1, -5]))
M3 = sp.Matrix([[0, 1, 0], [0, 0, 1], [-6, -11, -6]])
E('D1 third order char poly', M3.charpoly(lam).as_expr(), sp.expand((lam + 1) * (lam + 2) * (lam + 3)))
E('D1 third order eigenvalues', sorted(M3.eigenvals().keys()), [-3, -2, -1])
# companion eigenvalues equal roots, numerically, for the example in the python block
c.close('D1 block eigenvalues', sorted(np.linalg.eigvals(np.array([[0, 1], [-13, -4.0]])), key=lambda z: z.imag), [-2 - 3j, -2 + 3j])

# Practice
c.close('D1 A1 tripling time', np.log(3) / 0.6, 1.831, 1e-3)
c.close('D1 A1 value', 5 * np.exp(0.6 * np.log(3) / 0.6), 15)
x = sp.exp(-2 * t) - sp.exp(-3 * t)
E('D1 A2 residual', residual(x, 5, 6), 0)
E('D1 A2 start', [x.subs(t, 0), x.diff(t).subs(t, 0)], [0, 1])
c.true('D1 A2 has a single maximum then decays', (lambda tt: np.argmax(tt) > 0 and np.argmax(tt) < len(tt) - 1)(np.exp(-2 * np.linspace(0, 6, 600)) - np.exp(-3 * np.linspace(0, 6, 600))))
F2 = 6 * X - X**2 - 8
E('D1 B1 factorisation', sp.expand(-(X - 2) * (X - 4)), F2)
E('D1 B1 slopes', [sp.diff(F2, X).subs(X, v) for v in (2, 4)], [2, -2])
fb = lambda s, y: 6 * y - y**2 - 8
c.close('D1 B1 from 3 goes to 4', solve_ivp(fb, [0, 20], [3.0], rtol=1e-10, atol=1e-12).y[0, -1], 4.0, 1e-6)
ev = lambda s, y: y[0] + 1e6
ev.terminal = True
sol = solve_ivp(fb, [0, 20], [1.0], events=ev, rtol=1e-10, atol=1e-12)
c.true('D1 B1 from 1 reaches -1e6 in finite time', sol.status == 1 and sol.t[-1] < 5)
E('D1 C1 critical b', sp.solve(sp.Eq(bb**2 - 64, 0), bb), [-8, 8])
E('D1 C1 roots for b=2', sorted(sp.solve(X**2 + 2 * X + 16, X), key=sp.im), [-1 - sp.sqrt(15) * sp.I, -1 + sp.sqrt(15) * sp.I])
c.close('D1 C1 frequency', np.sqrt(15), 3.873, 1e-3)
x = (1 + 2 * t) * sp.exp(-2 * t)
E('D1 D1 residual', residual(x, 4, 4), 0)
E('D1 D1 start', [x.subs(t, 0), x.diff(t).subs(t, 0)], [1, 0])
k = np.log(7 / 4) / 10
c.close('D1 E1 k', k, 0.0560, 1e-3)
c.close('D1 E1 T(10)', 20 + 70 * np.exp(-k * 10), 60)
c.close('D1 E1 time to 30', np.log(7) / k, 34.8, 1e-2)
c.close('D1 E1 numeric', solve_ivp(lambda s, y: -k * (y - 20), [0, np.log(7) / k], [90.0], rtol=1e-11, atol=1e-12).y[0, -1], 30, 1e-6)
# Self-test
c.close('D1 S1 halving time a=-4', np.log(2) / 4, 0.173, 1e-3)
E('D1 S2 slopes of x(x-3)', [sp.diff(X * (X - 3), X).subs(X, v) for v in (0, 3)], [-3, 3])
E('D1 S4 roots of r^2+2r+10', sorted(sp.solve(X**2 + 2 * X + 10, X), key=sp.im), [-1 - 3 * sp.I, -1 + 3 * sp.I])
E('D1 S4 trace and determinant', [sp.Matrix([[0, 1], [-10, -2]]).trace(), sp.Matrix([[0, 1], [-10, -2]]).det()], [-2, 10])
# Go further: energy decreases
xs, vs = sp.symbols('xs vs')
E('D1 energy derivative', sp.expand(vs * (-bb * vs - cc * xs) + cc * xs * vs), -bb * vs**2)
E('D1 go-further logistic partial fractions', sp.apart(1 / (X * (3 - X)), X), R(1, 3) / X + R(1, 3) / (3 - X))

# ---- figures (Day 1)
E('D1 fig second-order underdamped velocity', sp.simplify((sp.exp(-2 * t) * (sp.cos(3 * t) + R(2, 3) * sp.sin(3 * t))).diff(t)), sp.exp(-2 * t) * (-R(13, 3)) * sp.sin(3 * t))
xo = R(5, 3) * sp.exp(-2 * t) - R(2, 3) * sp.exp(-5 * t)
E('D1 fig overdamped velocity', xo.diff(t), -R(10, 3) * sp.exp(-2 * t) + R(10, 3) * sp.exp(-5 * t))
E('D1 fig critical velocity', ((1 + 3 * t) * sp.exp(-3 * t)).diff(t), -9 * t * sp.exp(-3 * t))

# =================================================================== Day 2
def sym_eigs(A):
    return sorted(sp.Matrix(A).eigenvals().keys(), key=lambda z: (sp.re(z), sp.im(z)))


# Plan-block checks (verified, not new material)
E('D2 plan (a) trace and det of A', [sp.Matrix([[0, 1], [-2, -3]]).trace(), sp.Matrix([[0, 1], [-2, -3]]).det()], [-3, 2])
c.true('D2 plan (a) discriminant positive, stable node', 9 - 8 > 0)
E('D2 plan (b) eigenvalues of B', sym_eigs([[-1, 2], [-2, -1]]), [-1 - 2 * sp.I, -1 + 2 * sp.I])
E('D2 plan (c) eigenvalues of C', sym_eigs([[0, 1], [-1, 0]]), [-sp.I, sp.I])
E('D2 plan (d) trace and det of B', [sp.Matrix([[-1, 2], [-2, -1]]).trace(), sp.Matrix([[-1, 2], [-2, -1]]).det()], [-2, 5])

# Section 1: the eigenvector solution, general check
A, v, lam_s = sp.Matrix([[sp.Symbol('p'), sp.Symbol('q')], [sp.Symbol('r'), sp.Symbol('s')]]), sp.Matrix(sp.symbols('v1 v2')), sp.Symbol('lam')
c.true('D2 e^(lam t) v solves x\'=Ax iff Av=lam v', sp.simplify((sp.exp(lam_s * t) * v).diff(t) - A * sp.exp(lam_s * t) * v - sp.exp(lam_s * t) * (lam_s * v - A * v)) == sp.zeros(2, 1))

# Worked example 1: node
A1 = sp.Matrix([[-4, 2], [1, -3]])
E('D2 ex1 char poly', A1.charpoly(lam_s).as_expr(), sp.expand((lam_s + 2) * (lam_s + 5)))
E('D2 ex1 eigenvalues', sym_eigs(A1), [-5, -2])
E('D2 ex1 A v1', A1 * sp.Matrix([1, 1]), -2 * sp.Matrix([1, 1]))
E('D2 ex1 A v2', A1 * sp.Matrix([2, -1]), -5 * sp.Matrix([2, -1]))
E('D2 ex1 coefficients', sp.Matrix([[1, 2], [1, -1]]).solve(sp.Matrix([3, 1])), sp.Matrix([R(5, 3), R(2, 3)]))
x = R(5, 3) * sp.exp(-2 * t) * sp.Matrix([1, 1]) + R(2, 3) * sp.exp(-5 * t) * sp.Matrix([2, -1])
E('D2 ex1 solves the ODE', x.diff(t) - A1 * x, sp.zeros(2, 1))
E('D2 ex1 start', x.subs(t, 0), sp.Matrix([3, 1]))
E('D2 ex1 x\'(0)', x.diff(t).subs(t, 0), sp.Matrix([-10, 0]))
E('D2 ex1 A x(0)', A1 * sp.Matrix([3, 1]), sp.Matrix([-10, 0]))
for T in (0.3, 1.2):
    c.close('D2 ex1 numeric at %g' % T, ivp(np.array(A1, float), [3, 1], T), np.array(x.subs(t, T), float).ravel(), 1e-8)
c.true('D2 ex1 decays', abs(np.array(x.subs(t, 8), float)).max() < 1e-6)
# Worked example 2: saddle
A2 = sp.Matrix([[1, 2], [3, 0]])
E('D2 ex2 char poly', A2.charpoly(lam_s).as_expr(), sp.expand((lam_s - 3) * (lam_s + 2)))
E('D2 ex2 A (1,1)', A2 * sp.Matrix([1, 1]), 3 * sp.Matrix([1, 1]))
E('D2 ex2 A (2,-3)', A2 * sp.Matrix([2, -3]), -2 * sp.Matrix([2, -3]))
E('D2 ex2 coefficients', sp.Matrix([[1, 2], [1, -3]]).solve(sp.Matrix([1, 0])), sp.Matrix([R(3, 5), R(1, 5)]))
x = R(3, 5) * sp.exp(3 * t) * sp.Matrix([1, 1]) + R(1, 5) * sp.exp(-2 * t) * sp.Matrix([2, -3])
E('D2 ex2 solves the ODE', x.diff(t) - A2 * x, sp.zeros(2, 1))
E('D2 ex2 start', x.subs(t, 0), sp.Matrix([1, 0]))
c.close('D2 ex2 numeric at 1', ivp(np.array(A2, float), [1, 0], 1.0), np.array(x.subs(t, 1), float).ravel(), 1e-7)
c.true('D2 ex2 start on the stable line decays', np.linalg.norm(ivp(np.array(A2, float), [2, -3], 6.0)) < 1e-4)
c.true('D2 ex2 generic start grows', np.linalg.norm(ivp(np.array(A2, float), [1, 0], 6.0)) > 1e6)
# Section 3: spiral formulas
a_, b_ = sp.symbols('a_ b_', real=True)
al, be = sp.symbols('alpha beta', real=True)
Av = sp.Matrix([[1, -5], [1, -3]])
E('D2 ex3 tau and det', [Av.trace(), Av.det()], [-2, 2])
E('D2 ex3 eigenvalues', sym_eigs(Av), [-1 - sp.I, -1 + sp.I])
vv = sp.Matrix([2 + sp.I, 1])
E('D2 ex3 A v = lambda v', Av * vv, (-1 + sp.I) * vv)
z = sp.exp((-1 + sp.I) * t) * vv
u = sp.exp(-t) * sp.Matrix([2 * sp.cos(t) - sp.sin(t), sp.cos(t)])
w = sp.exp(-t) * sp.Matrix([2 * sp.sin(t) + sp.cos(t), sp.sin(t)])
E('D2 ex3 u solves', u.diff(t) - Av * u, sp.zeros(2, 1))
E('D2 ex3 w solves', w.diff(t) - Av * w, sp.zeros(2, 1))
E('D2 ex3 u = Re z', sp.simplify(z.applyfunc(lambda q: sp.re(sp.expand_complex(q))) - u), sp.zeros(2, 1))
E('D2 ex3 w = Im z', sp.simplify(z.applyfunc(lambda q: sp.im(sp.expand_complex(q))) - w), sp.zeros(2, 1))
E('D2 ex3 u(0), w(0)', [u.subs(t, 0)[0], u.subs(t, 0)[1], w.subs(t, 0)[0], w.subs(t, 0)[1]], [2, 1, 1, 0])
x = u - w
E('D2 ex3 x closed form', sp.simplify(x), sp.simplify(sp.exp(-t) * sp.Matrix([sp.cos(t) - 3 * sp.sin(t), sp.cos(t) - sp.sin(t)])))
E('D2 ex3 start', x.subs(t, 0), sp.Matrix([1, 1]))
xx = sp.exp(-t) * sp.Matrix([sp.cos(t) - 3 * sp.sin(t), sp.cos(t) - sp.sin(t)])
E('D2 ex3 solves ODE', sp.simplify(xx.diff(t) - Av * xx), sp.zeros(2, 1))
E('D2 ex3 x1\'', sp.simplify(xx[0].diff(t)), sp.simplify(sp.exp(-t) * (-4 * sp.cos(t) + 2 * sp.sin(t))))
E('D2 ex3 x2\'', sp.simplify(xx[1].diff(t)), sp.simplify(-2 * sp.exp(-t) * sp.cos(t)))
E('D2 ex3 x\'(0)', xx.diff(t).subs(t, 0), sp.Matrix([-4, -2]))
E('D2 ex3 A x(0)', Av * sp.Matrix([1, 1]), sp.Matrix([-4, -2]))
for T in (0.7, 2.5):
    c.close('D2 ex3 numeric at %g' % T, ivp(np.array(Av, float), [1, 1], T), np.array(xx.subs(t, T), float).ravel(), 1e-8)
c.close('D2 ex3 shrink per turn', np.exp(-2 * np.pi), 0.0019, 1e-3)
E('D2 ex3 velocity at (1,0)', Av * sp.Matrix([1, 0]), sp.Matrix([1, 1]))
# complex solution general formulas (Re and Im of e^{lambda t}(a + i b))
aa, bb2 = sp.Matrix(sp.symbols('a1 a2', real=True)), sp.Matrix(sp.symbols('b1 b2', real=True))
zz = sp.exp((al + sp.I * be) * t) * (aa + sp.I * bb2)
zz = zz.applyfunc(sp.expand_complex)
E('D2 Re formula', sp.simplify(zz.applyfunc(sp.re) - sp.exp(al * t) * (sp.cos(be * t) * aa - sp.sin(be * t) * bb2)), sp.zeros(2, 1))
E('D2 Im formula', sp.simplify(zz.applyfunc(sp.im) - sp.exp(al * t) * (sp.sin(be * t) * aa + sp.cos(be * t) * bb2)), sp.zeros(2, 1))
# Worked example 4: centre
A4 = sp.Matrix([[1, -2], [5, -1]])
E('D2 ex4 tau det', [A4.trace(), A4.det()], [0, 9])
E('D2 ex4 eigenvalues', sym_eigs(A4), [-3 * sp.I, 3 * sp.I])
v4 = sp.Matrix([2, 1 - 3 * sp.I])
E('D2 ex4 eigenvector for 3i', A4 * v4, 3 * sp.I * v4)
a4, b4 = sp.Matrix([2, 1]), sp.Matrix([0, -3])
E('D2 ex4 start = a/2 + b/6', a4 / 2 + b4 / 6, sp.Matrix([1, 0]))
u4 = sp.cos(3 * t) * a4 - sp.sin(3 * t) * b4
w4 = sp.sin(3 * t) * a4 + sp.cos(3 * t) * b4
x = sp.Matrix([sp.cos(3 * t) + sp.sin(3 * t) / 3, R(5, 3) * sp.sin(3 * t)])
E('D2 ex4 u/2 + w/6', u4 / 2 + w4 / 6, x)
E('D2 ex4 solves', x.diff(t) - A4 * x, sp.zeros(2, 1))
E('D2 ex4 start', x.subs(t, 0), sp.Matrix([1, 0]))
E('D2 ex4 returns after 2 pi/3', x.subs(t, 2 * sp.pi / 3), sp.Matrix([1, 0]))
c.true('D2 ex4 distance from 0 varies', abs(float((x.T * x)[0].subs(t, sp.pi / 6)) - 1) > 1)
c.close('D2 ex4 numeric', ivp(np.array(A4, float), [1, 0], 1.7), np.array(x.subs(t, 1.7), float).ravel(), 1e-8)
E('D2 ex4 velocity at (1,0) (counter-clockwise)', A4 * sp.Matrix([1, 0]), sp.Matrix([1, 5]))
# Section 4: trace-determinant
pp, qq, rr, ss = sp.symbols('p q r s')
E('D2 char poly general', (sp.Matrix([[pp, qq], [rr, ss]]) - lam_s * sp.eye(2)).det(), lam_s**2 - (pp + ss) * lam_s + (pp * ss - qq * rr))
E('D2 alpha beta^2 product', (al + sp.I * be) * (al - sp.I * be), al**2 + be**2)
# classification by random sampling against eigenvalues (checks the table and the theorem)
rng = np.random.default_rng(7)
okstab = okclass = True
for _ in range(4000):
    Ar = rng.normal(size=(2, 2)) * 2
    tau, de = np.trace(Ar), np.linalg.det(Ar)
    ev = np.linalg.eigvals(Ar)
    stable = ev.real.max() < 0
    okstab &= (stable == (tau < 0 and de > 0))
    if de < 0: kind = 'saddle'; okclass &= (abs(ev.imag).max() < 1e-12 and ev.real.min() < 0 < ev.real.max())
    elif tau**2 - 4 * de > 0: okclass &= (abs(ev.imag).max() < 1e-12 and (ev.real.max() < 0 or ev.real.min() > 0))
    else: okclass &= (abs(ev.imag).max() > 0 and np.allclose(ev.real, tau / 2) and np.allclose(abs(ev.imag), np.sqrt(de - tau**2 / 4)))
c.true('D2 theorem: stable iff tau<0 and det>0 (4000 random matrices)', okstab)
c.true('D2 table: node, saddle, spiral regions and beta formula (4000 random matrices)', okclass)
# Worked example 5
M5 = sp.Matrix([[3, -2], [4, -1]])
E('D2 ex5 tau det disc', [M5.trace(), M5.det(), M5.trace()**2 - 4 * M5.det()], [2, 5, -16])
E('D2 ex5 eigenvalues', sym_eigs(M5), [1 - 2 * sp.I, 1 + 2 * sp.I])
c.close('D2 ex5 period', 2 * np.pi / 2, np.pi)
N5 = sp.Matrix([[-3, 1], [1, -3]])
E('D2 ex5 N tau det disc', [N5.trace(), N5.det(), N5.trace()**2 - 4 * N5.det()], [-6, 8, 4])
E('D2 ex5 N eigenvalues', sym_eigs(N5), [-4, -2])
# python block
def classify(Ax):
    Ax = np.array(Ax, float)
    tau, det = np.trace(Ax), np.linalg.det(Ax)
    if abs(det) < 1e-9: return 'zero eigenvalue'
    if det < 0: return 'saddle'
    if abs(tau) < 1e-9: return 'centre'
    kind = 'node' if tau**2 - 4 * det > -1e-9 else 'spiral'
    return ('stable ' if tau < 0 else 'unstable ') + kind
c.true('D2 block classifications', [classify(M) for M in ([[3, -2], [4, -1]], [[-3, 1], [1, -3]], [[1, 2], [2, 4]], [[-4, 1], [-1, -2]])] == ['unstable spiral', 'stable node', 'zero eigenvalue', 'stable node'])
E('D2 block [[1,2],[2,4]] eigenvalues', sym_eigs([[1, 2], [2, 4]]), [0, 5])

# Practice
A_ = sp.Matrix([[-2, 3], [-1, -4]])
E('D2 A1 tau det disc', [A_.trace(), A_.det(), A_.trace()**2 - 4 * A_.det()], [-6, 11, -8])
E('D2 A1 eigenvalues', sym_eigs(A_), [-3 - sp.sqrt(2) * sp.I, -3 + sp.sqrt(2) * sp.I])
E('D2 A1 sum and product', [-6, 9 + 2], [-6, 11])
A_ = sp.Matrix([[-3, 1], [2, -2]])
E('D2 A2 tau det', [A_.trace(), A_.det()], [-5, 4])
E('D2 A2 eigenvalues', sym_eigs(A_), [-4, -1])
E('D2 A2 A v1', A_ * sp.Matrix([1, 2]), -sp.Matrix([1, 2]))
E('D2 A2 A v2', A_ * sp.Matrix([1, -1]), -4 * sp.Matrix([1, -1]))
E('D2 A2 coefficients', sp.Matrix([[1, 1], [2, -1]]).solve(sp.Matrix([4, -1])), sp.Matrix([1, 3]))
x = sp.exp(-t) * sp.Matrix([1, 2]) + 3 * sp.exp(-4 * t) * sp.Matrix([1, -1])
E('D2 A2 solves', x.diff(t) - A_ * x, sp.zeros(2, 1))
E('D2 A2 start', x.subs(t, 0), sp.Matrix([4, -1]))
E('D2 A2 x\'(0)', x.diff(t).subs(t, 0), sp.Matrix([-13, 10]))
E('D2 A2 A x(0)', A_ * sp.Matrix([4, -1]), sp.Matrix([-13, 10]))
c.close('D2 A2 numeric', ivp(np.array(A_, float), [4, -1], 0.9), np.array(x.subs(t, 0.9), float).ravel(), 1e-8)
k = sp.symbols('k')
Bk = sp.Matrix([[0, 1], [k, -4]])
E('D2 B1 tau det disc', [Bk.trace(), Bk.det(), Bk.trace()**2 - 4 * Bk.det()], [-4, -k, 16 + 4 * k])
for kv in (-3, -4, -8, 0.5, 0):
    Bn = np.array(Bk.subs(k, kv), float)
    c.true('D2 B1 stability for k=%g' % kv, (np.linalg.eigvals(Bn).real.max() < -1e-12) == (kv < 0))
E('D2 B1 k=-3 eigenvalues', sym_eigs(Bk.subs(k, -3)), [-3, -1])
E('D2 B1 k=-4 eigenvalue', list(Bk.subs(k, -4).eigenvals().items()), [(-2, 2)])
E('D2 B1 k=-8 eigenvalues', sym_eigs(Bk.subs(k, -8)), [-2 - 2 * sp.I, -2 + 2 * sp.I])
E('D2 C1 critical b', sorted(sp.solve(sp.Symbol('b')**2 - 40, sp.Symbol('b'))), [-2 * sp.sqrt(10), 2 * sp.sqrt(10)])
c.close('D2 C1 critical b value', 2 * np.sqrt(10), 6.325, 1e-3)
E('D2 C1 beta at b=2', sp.sqrt(10 - R(4, 4)), 3)
Dd = sp.Matrix([[-1, 4], [2, -1]])
E('D2 D1 tau det', [Dd.trace(), Dd.det()], [-2, -7])
E('D2 D1 eigenvalues', sym_eigs(Dd), [-1 - 2 * sp.sqrt(2), -1 + 2 * sp.sqrt(2)])
c.close('D2 D1 eigenvalue values', np.linalg.eigvals(np.array(Dd, float)).real.max(), 1.83, 1e-2)
c.close('D2 D1 other eigenvalue value', np.linalg.eigvals(np.array(Dd, float)).real.min(), -3.83, 1e-2)
Ee = sp.Matrix([[-1, 1], [1, -1]])
E('D2 E1 tau det', [Ee.trace(), Ee.det()], [-2, 0])
E('D2 E1 eigenvalues', sym_eigs(Ee), [-2, 0])
E('D2 E1 coefficients', sp.Matrix([[1, 1], [1, -1]]).solve(sp.Matrix([3, 1])), sp.Matrix([2, 1]))
x = sp.Matrix([2, 2]) + sp.exp(-2 * t) * sp.Matrix([1, -1])
E('D2 E1 solves', x.diff(t) - Ee * x, sp.zeros(2, 1))
E('D2 E1 start', x.subs(t, 0), sp.Matrix([3, 1]))
E('D2 E1 conserved total', (sp.Matrix([1, 1]).T * x)[0], 4)
c.close('D2 E1 numeric limit', ivp(np.array(Ee, float), [3, 1], 20.0), [2, 2], 1e-8)
# Self-test
c.close('D2 S3 period', 2 * np.pi / 4, 1.571, 1e-3)
# Go further
E('D2 GF norm constant', sp.simplify(sp.diff(sp.Symbol('y1')**2 + sp.Symbol('y2')**2, sp.Symbol('y1')) * (sp.Symbol('be') * sp.Symbol('y2')) + sp.diff(sp.Symbol('y1')**2 + sp.Symbol('y2')**2, sp.Symbol('y2')) * (-sp.Symbol('be') * sp.Symbol('y1'))), 0)
# Figures (Day 2): the four example points and the eigenvalues printed in the figure titles
for name, Af, (tr_, de_), eigs in [('node', [[-4, 2], [1, -3]], (-7, 10), [-5, -2]), ('saddle', [[1, 2], [3, 0]], (1, -6), [-2, 3]),
                                   ('spiral', [[1, -5], [1, -3]], (-2, 2), [-1 - sp.I, -1 + sp.I]), ('centre', [[1, -2], [5, -1]], (0, 9), [-3 * sp.I, 3 * sp.I])]:
    Mf = sp.Matrix(Af)
    E('D2 fig %s trace det' % name, [Mf.trace(), Mf.det()], [tr_, de_])
    E('D2 fig %s eigenvalues' % name, sym_eigs(Mf), eigs)


# =================================================================== Day 1 (formal layer)
for av in (-0.7 + 2.0j, 0.3 - 1.5j):
    zz_ = sp.exp((sp.Float(av.real) + sp.I * sp.Float(av.imag)) * t)
    c.close('D1 Theorem 7.3 complex derivative', complex(zz_.diff(t).subs(t, 0.8)), av * complex(zz_.subs(t, 0.8)), 1e-9)
for cv in (4.0, 9.0):
    rate = lambda b: -max(np.roots([1, b, cv]).real)
    bs = np.linspace(0, 4 * np.sqrt(cv), 801)
    c.close('D1 critical damping gives the fastest decay, c=%g' % cv, rate(2 * np.sqrt(cv)), np.sqrt(cv), 1e-6)
    c.true('D1 no b decays faster than sqrt(c), c=%g' % cv, max(rate(b) for b in bs) <= np.sqrt(cv) + 1e-6)
ev1 = lambda s, y: y[0] + 1e8
ev1.terminal = True
sol = solve_ivp(lambda s, y: 6 * y - y**2 - 8, [0, 5], [1.0], events=ev1, rtol=1e-11, atol=1e-12)
c.close('D1 B1 blow-up time ln(3)/2', sol.t[-1], np.log(3) / 2, 1e-5)
c.close('D1 B1 blow-up time value', np.log(3) / 2, 0.549, 1e-3)

# =================================================================== Day 2 (formal layer)
p_, q_, r_, s_ = sp.symbols('p q r s')
Ag = sp.Matrix([[p_, q_], [r_, s_]])
E('D2 2x2 matrices satisfy A^2 - tr A + det I = 0', (Ag * Ag - Ag.trace() * Ag + Ag.det() * sp.eye(2)).applyfunc(sp.expand), sp.zeros(2, 2))
Ar = sp.Matrix([[-4, 1], [-1, -2]])
Nr = Ar + 3 * sp.eye(2)
E('D2 repeated eigenvalue: N^2 = 0', Nr * Nr, sp.zeros(2, 2))
x0s = sp.Matrix(sp.symbols('z1 z2'))
xr_ = sp.exp(-3 * t) * (x0s + t * Nr * x0s)
E('D2 Proposition 7.18 solves', (xr_.diff(t) - Ar * xr_).applyfunc(sp.simplify), sp.zeros(2, 1))
tt = np.linspace(0.01, 40, 4000)
for kk in (0.3, 1.0, 4.0):
    c.true('D2 t e^(-kt) <= 2/(k^2 t), k=%g' % kk, (tt * np.exp(-kk * tt) <= 2 / (kk**2 * tt) + 1e-12).all())


# =================================================================== Day 3
def M_(rows):
    return np.array(rows, dtype=float)


rng = np.random.default_rng(73)
ok = True
for _ in range(200):
    P1, P2 = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    ok &= np.linalg.norm(P1 @ P2) <= np.linalg.norm(P1) * np.linalg.norm(P2) + 1e-12
c.true('D3 Frobenius norm is submultiplicative (200 random pairs)', ok)
Ad = np.diag([0.3, -1.2, 2.0])
c.close('D3 diagonal matrix exponential', expm(Ad * 0.7), np.diag(np.exp(np.diag(Ad) * 0.7)))
Ag3 = rng.normal(size=(3, 3))
step = 1e-6
der = (expm(Ag3 * (0.4 + step)) - expm(Ag3 * (0.4 - step))) / (2 * step)
c.close('D3 derivative of e^(At) is A e^(At)', der, Ag3 @ expm(Ag3 * 0.4), 1e-6)
c.close('D3 and also e^(At) A', der, expm(Ag3 * 0.4) @ Ag3, 1e-6)
c.close('D3 inverse of e^(At)', expm(Ag3) @ expm(-Ag3), np.eye(3), 1e-9)
c.close('D3 semigroup rule', expm(Ag3 * 1.1), expm(Ag3 * 0.4) @ expm(Ag3 * 0.7), 1e-9)
# the non-commuting example
An, Bn_ = sp.Matrix([[1, 1], [0, 0]]), sp.Matrix([[0, 0], [1, 1]])
E('D3 A^2 = A', An * An, An)
E('D3 B^2 = B', Bn_ * Bn_, Bn_)
E('D3 (A+B)^2 = 2(A+B)', (An + Bn_)**2, 2 * (An + Bn_))
eAB = sp.eye(2) + (sp.E**2 - 1) / 2 * (An + Bn_)
E('D3 e^(A+B)', eAB, sp.Matrix([[sp.E**2 + 1, sp.E**2 - 1], [sp.E**2 - 1, sp.E**2 + 1]]) / 2)
c.close('D3 e^(A+B) numeric', expm(M_(An + Bn_)), np.array(eAB.evalf(), float))
c.close('D3 e^A = I + (e-1)A', expm(M_(An)), np.eye(2) + (np.e - 1) * M_(An))
c.close('D3 e^B = I + (e-1)B', expm(M_(Bn_)), np.eye(2) + (np.e - 1) * M_(Bn_))
c.close('D3 e^A e^B', expm(M_(An)) @ expm(M_(Bn_)), [[np.e**2 - np.e + 1, np.e**2 - np.e], [np.e - 1, np.e]])
c.true('D3 AB differs from BA', An * Bn_ != Bn_ * An)

# Worked example 1
W1 = sp.Matrix([[-6, 4], [-3, 1]])
lam_ = sp.Symbol('lam')
E('D3 ex1 trace det', [W1.trace(), W1.det()], [-5, 6])
E('D3 ex1 char poly', W1.charpoly(lam_).as_expr(), sp.expand((lam_ + 2) * (lam_ + 3)))
E('D3 ex1 A v1', W1 * sp.Matrix([1, 1]), -2 * sp.Matrix([1, 1]))
E('D3 ex1 A v2', W1 * sp.Matrix([4, 3]), -3 * sp.Matrix([4, 3]))
S1 = sp.Matrix([[1, 4], [1, 3]])
E('D3 ex1 det S', S1.det(), -1)
E('D3 ex1 S inverse', S1.inv(), sp.Matrix([[-3, 4], [1, -1]]))
E('D3 ex1 coefficients', S1.inv() * sp.Matrix([2, 1]), sp.Matrix([-2, 1]))
e2, e3 = sp.exp(-2 * t), sp.exp(-3 * t)
u = -2 * e2 * sp.Matrix([1, 1]) + e3 * sp.Matrix([4, 3])
eW = sp.Matrix([[-3 * e2 + 4 * e3, 4 * e2 - 4 * e3], [-3 * e2 + 3 * e3, 4 * e2 - 3 * e3]])
E('D3 ex1 matrix = S e^(Lt) S^-1', (S1 * sp.diag(e2, e3) * S1.inv() - eW).applyfunc(sp.expand), sp.zeros(2, 2))
E('D3 ex1 matrix at 0', eW.subs(t, 0), sp.eye(2))
E('D3 ex1 u = e^(At) u0', (eW * sp.Matrix([2, 1]) - u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 ex1 solves', (u.diff(t) - W1 * u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 ex1 u\'(0)', u.diff(t).subs(t, 0), sp.Matrix([-8, -5]))
E('D3 ex1 A u0', W1 * sp.Matrix([2, 1]), sp.Matrix([-8, -5]))
c.close('D3 ex1 numeric e^(At)', expm(M_(W1) * 0.8), np.array(eW.subs(t, 0.8).evalf(), float))
c.close('D3 ex1 late behaviour', np.exp(2 * 20) * expm(M_(W1) * 20) @ [2, 1], [-2, -2], 1e-6)

# Worked example 2
W2, K = sp.Matrix([[-2, -3], [3, -2]]), sp.Matrix([[0, -3], [3, 0]])
E('D3 ex2 split', -2 * sp.eye(2) + K, W2)
E('D3 ex2 K^2 = -9I', K * K, -9 * sp.eye(2))
eK = sp.cos(3 * t) * sp.eye(2) + sp.sin(3 * t) / 3 * K
E('D3 ex2 e^(Kt) is a rotation', eK, sp.Matrix([[sp.cos(3 * t), -sp.sin(3 * t)], [sp.sin(3 * t), sp.cos(3 * t)]]))
c.close('D3 ex2 numeric', expm(M_(W2) * 0.9), np.exp(-1.8) * np.array([[np.cos(2.7), -np.sin(2.7)], [np.sin(2.7), np.cos(2.7)]]))
E('D3 ex2 eigenvalues', sym_eigs(W2), [-2 - 3 * sp.I, -2 + 3 * sp.I])

# Worked example 3 (defective)
W3 = sp.Matrix([[-5, 4], [-1, -1]])
N3 = W3 + 3 * sp.eye(2)
E('D3 ex3 trace det', [W3.trace(), W3.det()], [-6, 9])
E('D3 ex3 N', N3, sp.Matrix([[-2, 4], [-1, 2]]))
E('D3 ex3 N^2', N3 * N3, sp.zeros(2, 2))
E('D3 ex3 eigenvector', N3 * sp.Matrix([2, 1]), sp.zeros(2, 1))
c.true('D3 ex3 one eigenvector direction', N3.rank() == 1)
eW3 = sp.exp(-3 * t) * sp.Matrix([[1 - 2 * t, 4 * t], [-t, 1 + 2 * t]])
c.close('D3 ex3 numeric e^(At)', expm(M_(W3) * 0.7), np.array(eW3.subs(t, 0.7).evalf(), float))
u = sp.exp(-3 * t) * sp.Matrix([4 * t, 1 + 2 * t])
E('D3 ex3 solves', (u.diff(t) - W3 * u).applyfunc(sp.simplify), sp.zeros(2, 1))
E('D3 ex3 start and u\'(0)', [u.subs(t, 0)[0], u.subs(t, 0)[1], u.diff(t).subs(t, 0)[0], u.diff(t).subs(t, 0)[1]], [0, 1, 4, -1])
E('D3 ex3 A u0', W3 * sp.Matrix([0, 1]), sp.Matrix([4, -1]))
c.true('D3 ex3 first component peaks at 1/3', sp.solve(u[0].diff(t), t) == [R(1, 3)])

# Worked example 4 (3x3 nilpotent)
N4 = sp.Matrix([[0, 2, 1], [0, 0, 3], [0, 0, 0]])
E('D3 ex4 N^2', N4**2, sp.Matrix([[0, 0, 6], [0, 0, 0], [0, 0, 0]]))
E('D3 ex4 N^3', N4**3, sp.zeros(3, 3))
eN4 = sp.Matrix([[1, 2 * t, t + 3 * t**2], [0, 1, 3 * t], [0, 0, 1]])
E('D3 ex4 series', sp.eye(3) + N4 * t + N4**2 * t**2 / 2, eN4)
c.close('D3 ex4 numeric', expm(M_(N4) * 1.3), np.array(eN4.subs(t, R(13, 10)).evalf(), float))

# Proposition 7.31 and the transient example (Figure 7.5)
T_ = sp.Matrix([[-1, 10], [0, -3]])
E('D3 transient eigenvalues', sym_eigs(T_), [-3, -1])
u = sp.Matrix([5 * (sp.exp(-t) - sp.exp(-3 * t)), sp.exp(-3 * t)])
E('D3 transient solves', (u.diff(t) - T_ * u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 transient start', u.subs(t, 0), sp.Matrix([0, 1]))
c.close('D3 transient peak time', float(sp.log(3) / 2), 0.549, 1e-3)
E('D3 transient peak of first component', u[0].diff(t).subs(t, sp.log(3) / 2), 0)
c.close('D3 transient peak value', float(u[0].subs(t, sp.log(3) / 2)), 1.92, 5e-3)
c.close('D3 transient numeric', ivp(M_(T_), [0, 1], 0.55), np.array(u.subs(t, R(55, 100)).evalf(), float).ravel(), 1e-8)
lengths = [np.linalg.norm(expm(M_(T_) * s) @ [0, 1]) for s in np.linspace(0, 4, 400)]
c.true('D3 transient length rises to about two then falls', 1.9 < max(lengths) < 2.0 and lengths[-1] < 0.2)

# python block
term, total = np.eye(2), np.eye(2)
for k_ in range(1, 30):
    term = term @ M_(W1) * 0.5 / k_
    total = total + term
lv, Sv = np.linalg.eig(M_(W1))
c.close('D3 block series equals eigen formula', total, Sv @ np.diag(np.exp(lv * 0.5)) @ np.linalg.inv(Sv))
c.close('D3 block series equals expm', total, expm(M_(W1) * 0.5))

# Practice and self-test
E('D3 A1 e^(At)u0 solves', (sp.Matrix([3 * sp.exp(-4 * t), 2 * sp.exp(t / 2)]).diff(t) - sp.diag(-4, R(1, 2)) * sp.Matrix([3 * sp.exp(-4 * t), 2 * sp.exp(t / 2)])), sp.zeros(2, 1))
NA = sp.Matrix([[0, 0, 0], [4, 0, 0], [3, 2, 0]])
E('D3 A2 N^2', NA**2, sp.Matrix([[0, 0, 0], [0, 0, 0], [8, 0, 0]]))
E('D3 A2 N^3', NA**3, sp.zeros(3, 3))
eNA = sp.Matrix([[1, 0, 0], [4 * t, 1, 0], [3 * t + 4 * t**2, 2 * t, 1]])
E('D3 A2 series', sp.eye(3) + NA * t + NA**2 * t**2 / 2, eNA)
E('D3 A2 derivative at 0 is N', eNA.diff(t).subs(t, 0), NA)
B1m = sp.Matrix([[1, -4], [2, -5]])
S2 = sp.Matrix([[2, 1], [1, 1]])
E('D3 B1 trace det', [B1m.trace(), B1m.det()], [-4, 3])
E('D3 B1 A v1', B1m * sp.Matrix([2, 1]), -sp.Matrix([2, 1]))
E('D3 B1 A v2', B1m * sp.Matrix([1, 1]), -3 * sp.Matrix([1, 1]))
E('D3 B1 S inverse', S2.inv(), sp.Matrix([[1, -1], [-1, 2]]))
e1, e3 = sp.exp(-t), sp.exp(-3 * t)
eB = sp.Matrix([[2 * e1 - e3, -2 * e1 + 2 * e3], [e1 - e3, -e1 + 2 * e3]])
E('D3 B1 matrix', (S2 * sp.diag(e1, e3) * S2.inv() - eB).applyfunc(sp.expand), sp.zeros(2, 2))
E('D3 B1 coefficients', S2.inv() * sp.Matrix([3, 1]), sp.Matrix([2, -1]))
u = sp.Matrix([4 * e1 - e3, 2 * e1 - e3])
E('D3 B1 u', (eB * sp.Matrix([3, 1]) - u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 B1 solves', (u.diff(t) - B1m * u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 B1 u\'(0)', u.diff(t).subs(t, 0), sp.Matrix([-1, 1]))
E('D3 B1 A u0', B1m * sp.Matrix([3, 1]), sp.Matrix([-1, 1]))
C1m = sp.Matrix([[-4, 1], [-1, -2]])
NC = C1m + 3 * sp.eye(2)
E('D3 C1 trace det', [C1m.trace(), C1m.det()], [-6, 9])
E('D3 C1 N', NC, sp.Matrix([[-1, 1], [-1, 1]]))
E('D3 C1 N^2', NC * NC, sp.zeros(2, 2))
c.true('D3 C1 defective', NC.rank() == 1 and NC * sp.Matrix([1, 1]) == sp.zeros(2, 1))
eC = sp.exp(-3 * t) * sp.Matrix([[1 - t, t], [-t, 1 + t]])
c.close('D3 C1 numeric e^(At)', expm(M_(C1m) * 0.6), np.array(eC.subs(t, R(6, 10)).evalf(), float))
u = sp.exp(-3 * t) * sp.Matrix([1 + 2 * t, 3 + 2 * t])
E('D3 C1 u', (eC * sp.Matrix([1, 3]) - u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 C1 u\'(0)', u.diff(t).subs(t, 0), sp.Matrix([-1, -7]))
E('D3 C1 A u0', C1m * sp.Matrix([1, 3]), sp.Matrix([-1, -7]))
D1m = sp.Matrix([[-1, 0], [2, -1]])
wrong = sp.Matrix([[sp.exp(-t), 1], [sp.exp(2 * t), sp.exp(-t)]])
E('D3 D1 the wrong matrix at 0 is all ones', wrong.subs(t, 0), sp.ones(2, 2))
eD = sp.exp(-t) * sp.Matrix([[1, 0], [2 * t, 1]])
c.close('D3 D1 correct e^(At)', expm(M_(D1m) * 1.4), np.array(eD.subs(t, R(14, 10)).evalf(), float))
E1m = sp.Matrix([[-3, 1], [1, -3]])
E('D3 E1 trace det', [E1m.trace(), E1m.det()], [-6, 8])
u = 2 * sp.exp(-2 * t) * sp.Matrix([1, 1]) + 2 * sp.exp(-4 * t) * sp.Matrix([1, -1])
E('D3 E1 solves', (u.diff(t) - E1m * u).applyfunc(sp.expand), sp.zeros(2, 1))
E('D3 E1 start', u.subs(t, 0), sp.Matrix([4, 0]))
E('D3 E1 sum and difference', sp.Matrix([u[0] + u[1], u[0] - u[1]]), sp.Matrix([4 * sp.exp(-2 * t), 4 * sp.exp(-4 * t)]))
# Go further
c.close('D3 GF det e^(At) = e^(tr A t)', np.linalg.det(expm(M_(W1) * 0.6)), np.exp(-5 * 0.6))
Sw = sp.Matrix([[0, 1], [1, 0]])
c.close('D3 GF cosh sinh', expm(M_(Sw) * 0.9), np.cosh(0.9) * np.eye(2) + np.sinh(0.9) * M_(Sw))

# =================================================================== Day 4
kk_ = sp.symbols('k', integer=True, nonnegative=True)
# Theorem 7.34: the power formula for a repeated eigenvalue
for lamv, Nm in ((R(1, 2), sp.Matrix([[-2, 4], [-1, 2]])), (R(-9, 10), sp.Matrix([[-1, 1], [-1, 1]]))):
    Am = lamv * sp.eye(2) + Nm
    for n_ in range(1, 7):
        E('D4 A^k = lam^k I + k lam^(k-1) N, k=%d' % n_, Am**n_, lamv**n_ * sp.eye(2) + n_ * lamv**(n_ - 1) * Nm)
    c.true('D4 repeated eigenvalue below one still decays', np.abs(np.linalg.matrix_power(M_(Am), 600)).max() < 1e-10)

# Figure 7.6
Af = M_([[0.5, -0.6], [0.6, 0.5]])
c.close('D4 fig eigenvalues', sorted(np.linalg.eigvals(Af), key=lambda z: z.imag), [0.5 - 0.6j, 0.5 + 0.6j])
c.close('D4 fig modulus', np.sqrt(0.61), 0.78, 2e-3)

# Worked example 1
P1 = sp.Matrix([[R(7, 10), R(2, 10)], [R(3, 10), R(2, 10)]])
E('D4 ex1 char poly', P1.charpoly(lam_).as_expr(), lam_**2 - R(9, 10) * lam_ + R(8, 100))
E('D4 ex1 A v1', P1 * sp.Matrix([2, 1]), R(8, 10) * sp.Matrix([2, 1]))
E('D4 ex1 A v2', P1 * sp.Matrix([1, -3]), R(1, 10) * sp.Matrix([1, -3]))
E('D4 ex1 start', sp.Matrix([2, 1]) + sp.Matrix([1, -3]), sp.Matrix([3, -2]))
E('D4 ex1 step one', P1 * sp.Matrix([3, -2]), sp.Matrix([R(17, 10), R(5, 10)]))
for n_ in (1, 4, 9):
    E('D4 ex1 expansion k=%d' % n_, P1**n_ * sp.Matrix([3, -2]), R(8, 10)**n_ * sp.Matrix([2, 1]) + R(1, 10)**n_ * sp.Matrix([1, -3]))
# python block
x10 = np.linalg.matrix_power(M_(P1), 10) @ [3.0, -2.0]
c.close('D4 block x10', x10, [2 * 0.8**10 + 0.1**10, 0.8**10 - 3 * 0.1**10])

# Section 2 comparison: lambda = -2 and 1/2
c.true('D4 lam=-2: ODE decays, recurrence grows', np.exp(-2 * 10) < 1e-6 and abs((-2.0)**10) > 1e3)
c.true('D4 lam=1/2: ODE grows, recurrence decays', np.exp(0.5 * 20) > 1e3 and 0.5**20 < 1e-5)


def rec(p, q, x0, x1, n):
    out = [x0, x1]
    for _ in range(n - 1):
        out.append(p * out[-1] + q * out[-2])
    return out


# Proposition 7.35: repeated root identity
rr, kv = sp.symbols('rr kv')
E('D4 k r^k obeys the rule for a double root', sp.simplify(((kv + 1) * rr**(kv + 1) - 2 * rr * kv * rr**kv + rr**2 * (kv - 1) * rr**(kv - 1)) / rr**(kv + 1)), 0)
# Worked example 2
seq = rec(1, 2, 0, 1, 12)
c.true('D4 ex2 terms', seq[:8] == [0, 1, 1, 3, 5, 11, 21, 43])
J2 = sp.Matrix([[1, 2], [1, 0]])
E('D4 ex2 A^2', J2**2, sp.Matrix([[3, 2], [1, 2]]))
E('D4 ex2 A^4', J2**4, sp.Matrix([[11, 10], [5, 6]]))
E('D4 ex2 A^6 = A^4 A^2', J2**4 * J2**2, sp.Matrix([[43, 42], [21, 22]]))
E('D4 ex2 A^6', J2**6, sp.Matrix([[43, 42], [21, 22]]))
E('D4 ex2 roots', sorted(sp.solve(X**2 - X - 2, X)), [-1, 2])
c.true('D4 ex2 closed form', all(seq[n_] == (2**n_ - (-1)**n_) // 3 and (2**n_ - (-1)**n_) % 3 == 0 for n_ in range(13)))
c.close('D4 ex2 ratios approach 2', [seq[k_ + 1] / seq[k_] for k_ in (4, 5, 6)], [11 / 5, 21 / 11, 43 / 21])
c.true('D4 ex2 ratio close to 2 far out', abs(rec(1, 2, 0, 1, 40)[-1] / rec(1, 2, 0, 1, 40)[-2] - 2) < 1e-9)
for n_ in range(1, 9):
    E('D4 GF rows of A^%d' % n_, J2**n_, sp.Matrix([[seq[n_ + 1], 2 * seq[n_]], [seq[n_], 2 * seq[n_ - 1]]]))
# Worked example 3 (complex roots)
E('D4 ex3 roots', sorted(sp.solve(X**2 - X + R(1, 2), X), key=sp.im), [R(1, 2) - sp.I / 2, R(1, 2) + sp.I / 2])
c.close('D4 ex3 polar form', np.exp(1j * np.pi / 4) / np.sqrt(2), 0.5 + 0.5j)
seq3 = rec(1, -0.5, 1.0, 1.0, 16)
c.close('D4 ex3 terms', seq3[:9], [1, 1, 0.5, 0, -0.25, -0.25, -0.125, 0, 1 / 16])
c.close('D4 ex3 closed form', seq3, [2**(-k_ / 2) * (np.cos(k_ * np.pi / 4) + np.sin(k_ * np.pi / 4)) for k_ in range(17)])
c.close('D4 ex3 factor per period', seq3[8] / seq3[0], 1 / 16)

# Worked example 4 (affine)
x_, out = 0.0, [0.0]
for _ in range(12):
    x_ = -0.75 * x_ + 7
    out.append(x_)
c.close('D4 ex4 fixed point', 7 / 1.75, 4)
c.close('D4 ex4 terms', out[:4], [0, 7, 1.75, 5.6875])
c.close('D4 ex4 formula', out, [4 - 4 * (-0.75)**k_ for k_ in range(13)])
# Theorem 7.38 vector form on random data
Av_, bv = 0.4 * rng.normal(size=(3, 3)), rng.normal(size=3)
xs_ = np.linalg.solve(np.eye(3) - Av_, bv)
y_ = x0_ = rng.normal(size=3)
for _ in range(5):
    y_ = Av_ @ y_ + bv
c.close('D4 Theorem 7.38 (ii)', y_, xs_ + np.linalg.matrix_power(Av_, 5) @ (x0_ - xs_))

# Proposition 7.39 and Figure 7.7
c.close('D4 sampling u((k+1)h) = e^(Ah) u(kh)', expm(M_(W1) * 1.5) @ [2, 1], expm(M_(W1) * 0.5) @ (expm(M_(W1) * 1.0) @ [2, 1]))
c.close('D4 e^(Ah) v = e^(lam h) v', expm(M_(W1) * 0.5) @ [4, 3], np.exp(-1.5) * np.array([4, 3]))
for lv_ in (-1.5, -0.4 + 2j, -0.4 - 2j, 0.3 + 1j, 0.3 - 1j):
    c.true('D4 fig: inside the unit disc iff Re < 0', (abs(np.exp(0.5 * lv_)) < 1) == (lv_.real < 0))
# Week 12 link
Pm = M_([[0.9, 0.1], [0.5, 0.5]])
c.close('D4 rows of P add to one', Pm.sum(axis=1), [1, 1])
c.close('D4 eigenvalues of P transposed', sorted(np.linalg.eigvals(Pm.T).real), [0.4, 1.0])

# Practice and self-test
x_, out = 0.0, []
for _ in range(3):
    x_ = -0.6 * x_ + 8
    out.append(x_)
c.close('D4 A1 fixed point', 8 / 1.6, 5)
c.close('D4 A1 steps', out, [8, 3.2, 6.08])
c.close('D4 A1 formula', 5 - 5 * (-0.6)**3, 6.08)
Pp, Qq = M_([[0.3, 0.6], [0.2, 0.7]]), M_([[0.6, -0.9], [0.9, 0.6]])
c.close('D4 A2 P eigenvalues', sorted(np.linalg.eigvals(Pp).real), [0.1, 0.9])
c.close('D4 A2 Q eigenvalues', sorted(np.linalg.eigvals(Qq), key=lambda z: z.imag), [0.6 - 0.9j, 0.6 + 0.9j])
c.close('D4 A2 modulus', np.sqrt(1.17), 1.082, 1e-3)
c.true('D4 A2 Q has all entries below one', np.abs(Qq).max() < 1)
B5 = sp.Matrix([[5, -6], [1, 0]])
E('D4 B1 A^2', B5**2, sp.Matrix([[19, -30], [5, -6]]))
E('D4 B1 A^4', B5**4, sp.Matrix([[211, -390], [65, -114]]))
seqb = rec(5, -6, 0, 1, 8)
c.true('D4 B1 x4, x5 and closed form', seqb[4] == 65 and seqb[5] == 211 and all(seqb[n_] == 3**n_ - 2**n_ for n_ in range(9)))
E('D4 B1 roots', sorted(sp.solve(X**2 - 5 * X + 6, X)), [2, 3])
seqc = rec(1, -0.25, 0, 1, 8)
c.close('D4 C1 terms', seqc[:6], [0, 1, 1, 0.75, 0.5, 0.3125])
c.close('D4 C1 closed form', seqc, [k_ * 2.0**(1 - k_) for k_ in range(9)])
D4m = M_([[-1.5, 1], [0, -0.2]])
c.close('D4 D1 eigenvalues', sorted(np.linalg.eigvals(D4m).real), [-1.5, -0.2])
c.close('D4 D1 eigenvector orbit', np.linalg.matrix_power(D4m, 5) @ [1, 0], [(-1.5)**5, 0])
P2m = M_([[0.9, 0.5], [0.1, 0.5]])
c.close('D4 E1 eigenvalues', sorted(np.linalg.eigvals(P2m).real), [0.4, 1.0])
c.close('D4 E1 eigenvectors', [P2m @ [5, 1], P2m @ [1, -1]], [[5, 1], [0.4, -0.4]])
c.close('D4 E1 decomposition', np.array([5, 1]) / 6 - 5 / 6 * np.array([1, -1]), [0, 1])
for n_ in (1, 3, 8):
    pk = np.linalg.matrix_power(P2m, n_) @ [0, 1]
    c.close('D4 E1 p_%d' % n_, pk, np.array([5 / 6, 1 / 6]) - 5 / 6 * 0.4**n_ * np.array([1, -1]))
    c.close('D4 E1 entries add to one, k=%d' % n_, pk.sum(), 1)
c.true('D4 S1 first below half at k=7', 0.9**7 < 0.5 <= 0.9**6)
c.close('D4 S1 ln2 ratio', np.log(2) / -np.log(0.9), 6.58, 1e-3)
E('D4 S3 roots of the companion matrix', sym_eigs([[3, -2], [1, 0]]), [1, 2])
c.close('D4 S4 fixed point', 4 / 0.8, 5)
seq6 = rec(1, -1, 2, 7, 18)
c.true('D4 GF period six', all(seq6[n_] == seq6[n_ + 6] for n_ in range(12)))


# =================================================================== Day 5
def euler(f, x, h): return x + h * f(x)


def heun(f, x, h): return x + h / 2 * (f(x) + f(x + h * f(x)))


def rk4(f, x, h):
    k1 = f(x); k2 = f(x + h / 2 * k1); k3 = f(x + h / 2 * k2); k4 = f(x + h * k3)
    return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def run(method, f, x0, h, n):
    out = [x0]
    for _ in range(n):
        out.append(method(f, out[-1], h))
    return out


# Worked example 1
f4 = lambda x: -4 * x
ex = 3 * np.exp(-0.6)
c.close('D5 ex1 exact', ex, 1.6464, 1e-4)
c.close('D5 ex1 Euler', euler(f4, 3.0, 0.15), 1.2)
c.close('D5 ex1 Euler error', ex - 1.2, 0.446, 2e-3)
c.close('D5 ex1 Heun slopes', [f4(3.0), f4(1.2), (f4(3.0) + f4(1.2)) / 2], [-12, -4.8, -8.4])
c.close('D5 ex1 Heun', heun(f4, 3.0, 0.15), 1.74)
c.close('D5 ex1 Heun error', 1.74 - ex, 0.094, 5e-3)
e2 = run(euler, f4, 3.0, 0.075, 2)[-1]
h2 = run(heun, f4, 3.0, 0.075, 2)[-1]
c.close('D5 ex1 Euler two steps', e2, 1.47)
c.close('D5 ex1 Euler two-step error', ex - e2, 0.176, 3e-3)
c.close('D5 ex1 Heun multiplier', 1 - 0.3 + 0.3**2 / 2, 0.745)
c.close('D5 ex1 Heun two steps', h2, 1.6651, 1e-4)
c.close('D5 ex1 Heun two-step error', h2 - ex, 0.0186, 3e-3)
c.close('D5 ex1 Euler error ratio', (ex - 1.2) / (ex - e2), 2.5, 2e-2)
c.close('D5 ex1 Heun error ratio', (1.74 - ex) / (h2 - ex), 5.0, 1e-2)
ratios = []
for method in (euler, heun):
    er = [abs(run(method, f4, 3.0, 0.15 / n_, n_)[-1] - ex) for n_ in (64, 128)]
    ratios.append(er[0] / er[1])
c.close('D5 ex1 ratios approach 2 and 4', ratios, [2, 4], 3e-2)
# Worked example 2
fq = lambda x: -x**2
ee = run(euler, fq, 4.0, 0.0625, 4)
c.close('D5 ex2 Euler values', ee, [4, 3, 2.4375, 2.0662, 1.7993], 5e-5)
c.close('D5 ex2 Euler error', abs(ee[-1] - 2), 0.201, 3e-3)
hh = run(heun, fq, 4.0, 0.125, 2)
c.close('D5 ex2 Heun first slopes', [fq(4.0), fq(4.0 + 0.125 * fq(4.0))], [-16, -4])
c.close('D5 ex2 Heun values', hh[1:], [2.75, 2.0738], 5e-5)
c.close('D5 ex2 Heun error', abs(hh[-1] - 2), 0.074, 5e-3)
k1 = fq(4.0); k2 = fq(4 + 0.125 * k1); k3 = fq(4 + 0.125 * k2); k4 = fq(4 + 0.25 * k3)
c.close('D5 ex2 RK4 slopes', [k1, k2, k3, k4], [-16, -4, -12.25, -0.8789], 5e-5)
c.close('D5 ex2 RK4 value', rk4(fq, 4.0, 0.25), 1.9425, 5e-5)
c.close('D5 ex2 RK4 error', abs(rk4(fq, 4.0, 0.25) - 2), 0.057, 1e-2)
E('D5 ex2 exact solution', sp.diff(4 / (1 + 4 * t), t), -(4 / (1 + 4 * t))**2)
c.close('D5 ex2 exact value', 4 / (1 + 4 * 0.25), 2)

# Proposition 7.43: local errors scale as h^2 and h^3 (nonlinear test)
for method, p in ((euler, 2), (heun, 3)):
    le = [abs(1 / (1 + h_) - method(fq, 1.0, h_)) for h_ in (1e-2, 5e-3)]
    c.close('D5 local error order %d' % p, np.log2(le[0] / le[1]), p, 3e-2)
# Proposition 7.43 (ii) expansion of the Heun step for a quadratic f, symbolically
xs_, hs_ = sp.symbols('xs hs')
fs = xs_**2 - 3 * xs_ + 1
heun_step = xs_ + hs_ / 2 * (fs + fs.subs(xs_, xs_ + hs_ * fs))
E('D5 Heun step expansion', sp.expand(heun_step), sp.expand(xs_ + hs_ * fs + hs_**2 / 2 * sp.diff(fs, xs_) * fs + hs_**3 / 4 * sp.diff(fs, xs_, 2) * fs**2))
# Theorem 7.44 / Corollary 7.45: bound holds, Heun Lipschitz constant holds
fsin = np.sin
ref = solve_ivp(lambda s, y: np.sin(y), [0, 2], [1.0], rtol=1e-12, atol=1e-13).y[0, -1]
for n_ in (4, 16, 64):
    hv = 2 / n_
    c.true('D5 Euler bound holds, n=%d' % n_, abs(ref - run(euler, fsin, 1.0, hv, n_)[-1]) <= (1.0 * hv / 2) * (np.exp(2) - 1))
pairs = rng.uniform(-5, 5, size=(500, 2))
for hv in (0.1, 1.0):
    c.true('D5 Heun step map Lipschitz bound, h=%g' % hv, all(abs(heun(fsin, a_, hv) - heun(fsin, b_, hv)) <= (1 + hv + hv**2 / 2) * abs(a_ - b_) + 1e-12 for a_, b_ in pairs))

# Figure 7.8: slopes 1, 2, 4
for method, p in ((euler, 1), (heun, 2), (rk4, 4)):
    er = [abs(run(method, lambda x: -x, 1.0, 1 / n_, n_)[-1] - np.exp(-1)) for n_ in (32, 64)]
    c.close('D5 fig observed order %d' % p, np.log2(er[0] / er[1]), p, 5e-2)

# Proposition 7.47
z_, x_s, lm = sp.symbols('z x lm')
F_ = lambda y: lm * y
hsym = z_ / lm
E('D5 factor Euler', sp.expand(euler(F_, x_s, hsym) / x_s), 1 + z_)
E('D5 factor Heun', sp.expand(sp.simplify(heun(F_, x_s, hsym) / x_s)), 1 + z_ + z_**2 / 2)
E('D5 factor RK4', sp.expand(sp.simplify(rk4(F_, x_s, hsym) / x_s)), 1 + z_ + z_**2 / 2 + z_**3 / 6 + z_**4 / 24)
k1 = F_(x_s); k2 = F_(x_s + hsym / 2 * k1); k3 = F_(x_s + hsym / 2 * k2); k4 = F_(x_s + hsym * k3)
for q, want in zip((k1, k2, k3, k4), (z_, z_ + z_**2 / 2, z_ + z_**2 / 2 + z_**3 / 4, z_ + z_**2 + z_**3 / 2 + z_**4 / 4)):
    E('D5 RK4 h k value', sp.expand(sp.simplify(hsym * q / x_s)), want)
# Theorem 7.48
for al_, be_ in ((-1.0, 7.0), (-3.0, 0.0), (-0.2, 1.0), (0.0, 2.0), (0.5, 1.0)):
    steps = np.linspace(0.001, 1.5, 300)
    predicted = (al_ < 0) & (steps < -2 * al_ / (al_**2 + be_**2))
    c.true('D5 Euler step criterion for %g%+gi' % (al_, be_), ((np.abs(1 + steps * (al_ + 1j * be_)) < 1) == predicted).all())
# Worked example 3
c.close('D5 ex3 factors', [1 - 8 * h_ for h_ in (0.075, 0.1875, 0.3125)], [0.4, -0.5, -1.5])
c.close('D5 ex3 limit', 2 / 8, 0.25)
# Worked example 4
c.close('D5 ex4 limit', 2 * 1 / (1 + 49), 0.04)
c.close('D5 ex4 h=0.05', abs(1 + 0.05 * (-1 + 7j)), np.sqrt(1.025))
c.close('D5 ex4 h=0.05 value', np.sqrt(1.025), 1.012, 5e-4)
c.close('D5 ex4 h=0.02', abs(1 + 0.02 * (-1 + 7j)), np.sqrt(0.98))
c.close('D5 ex4 h=0.02 value', np.sqrt(0.98), 0.990, 1e-4)
# two rates
Ms = np.diag([-1.0, -50.0])
c.true('D5 rates -1 and -50: h<0.04', np.abs(np.linalg.eigvals(np.eye(2) + 0.039 * Ms)).max() < 1 < np.abs(np.linalg.eigvals(np.eye(2) + 0.041 * Ms)).max())
# real-axis limits of Heun and RK4
rk4R = lambda z: 1 + z + z**2 / 2 + z**3 / 6 + z**4 / 24
c.close('D5 Heun stops at -2', 1 - 2 + 2, 1)
root = min(np.roots([1 / 24, 1 / 6, 1 / 2, 1]).real[np.abs(np.roots([1 / 24, 1 / 6, 1 / 2, 1]).imag) < 1e-12])
c.close('D5 RK4 real limit', root, -2.785, 2e-4)
# Proposition 7.49 and Figure 7.9
J = M_([[0, -1], [1, 0]])
xv = np.array([0.6, -1.3])
for om, hv in ((3.0, 0.05), (-2.0, 0.4)):
    c.close('D5 rotation growth per step', np.linalg.norm(xv + hv * om * J @ xv) / np.linalg.norm(xv), np.sqrt(1 + (hv * om)**2))
c.close('D5 rotation eigenvalues', sorted(np.linalg.eigvals(np.eye(2) + 0.05 * 3 * J), key=lambda z: z.imag), [1 - 0.15j, 1 + 0.15j])
c.close('D5 growth per step value', np.sqrt(1.0225), 1.0112, 1e-4)
n_turns = int(round(2 * 2 * np.pi / 3 / 0.05))
c.true('D5 two turns are 84 steps', n_turns == 84)
c.close('D5 growth over two turns', 1.0225**42, 2.55, 3e-3)
pts = run(rk4, lambda y: -3 * J @ y, np.array([1.0, 0.0]), 0.05, 84)
c.true('D5 fig RK4 stays on the circle', max(abs(np.linalg.norm(p_) - 1) for p_ in pts) < 1e-4)
grow = [(1 + (3 * h_)**2)**(np.pi / (3 * h_)) for h_ in (0.1, 0.05, 0.025, 0.001)]
c.true('D5 smaller step: less growth per turn, never none', all(a_ > b_ > 1 for a_, b_ in zip(grow, grow[1:])))
# Go further moduli
yv = sp.symbols('y', real=True)
for label, poly, want in (('Heun', 1 + sp.I * yv - yv**2 / 2, 1 + yv**4 / 4),
                          ('RK4', 1 + sp.I * yv - yv**2 / 2 - sp.I * yv**3 / 6 + yv**4 / 24, 1 - yv**6 / 72 + yv**8 / 576)):
    E('D5 |R(iy)|^2 %s' % label, sp.expand(poly * sp.conjugate(poly)), want)
# python block
for method, target in ((euler, 2), (heun, 4)):
    er = [abs(run(method, fq, 1.0, 1 / n_, n_)[-1] - 0.5) for n_ in (20, 40, 80)]
    c.true('D5 block ratios near %d' % target, all(abs(er[i] / er[i + 1] - target) < 0.15 * target for i in (0, 1)))
# Practice and self-test
fsq = lambda x: x**2
c.close('D5 A1 exact', 1 / (1 - 0.25), 4 / 3)
c.close('D5 A1 Euler', euler(fsq, 1.0, 0.25), 1.25)
c.close('D5 A1 Euler error', 4 / 3 - 1.25, 0.083, 5e-3)
c.close('D5 A1 Heun slopes', [fsq(1.0), fsq(1.25), (1 + 1.5625) / 2], [1, 1.5625, 1.28125])
c.close('D5 A1 Heun', heun(fsq, 1.0, 0.25), 1.3203, 5e-5)
c.close('D5 A1 Heun error', 4 / 3 - heun(fsq, 1.0, 0.25), 0.013, 5e-3)
c.close('D5 A2 factors', [1 - 12 * h_ for h_ in (0.05, 0.125, 0.25)], [0.4, -0.5, -2])
c.close('D5 A2 limit', 2 / 12, 1 / 6)
E('D5 B1 square completion', sp.expand(((z_ + 1)**2 + 1) / 2), 1 + z_ + z_**2 / 2)
c.close('D5 B1 factors', [1 + z + z**2 / 2 for z in (-1.8, -3.0)], [0.82, 2.5])
C5 = sp.Matrix([[0, 1], [-25, -2]])
E('D5 C1 eigenvalues', sym_eigs(C5), [-1 - sp.sqrt(24) * sp.I, -1 + sp.sqrt(24) * sp.I])
c.close('D5 C1 modulus and limit', [abs(-1 + 1j * np.sqrt(24))**2, 2 / 25], [25, 0.08])
c.close('D5 C1 check h=0.05', abs(1 + 0.05 * (-1 + 1j * np.sqrt(24)))**2, 0.9625)
c.close('D5 D1 steps in one turn', 2 * np.pi / (5 * 0.001), 1257, 5e-4)
c.close('D5 D1 growth in one turn', (1 + 25e-6)**(np.pi / 0.005), 1.016, 3e-4)
c.close('D5 D1 growth in 100 turns', (1 + 25e-6)**(100 * np.pi / 0.005), 4.8, 3e-3)
c.close('D5 E1 largest h from the bound', 0.002 / (np.e - 1), 0.001164, 1e-4)
c.true('D5 E1 860 steps', int(np.ceil((np.e - 1) / 0.002)) == 860)
err = abs((1 - 1 / 860)**860 - np.exp(-1))
c.close('D5 E1 actual error', err, 0.000214, 3e-3)
c.true('D5 E1 bound more than four times the error', (np.e - 1) / (2 * 860) / err > 4)
c.close('D5 S3 limit', 2 / 100, 0.02)
c.close('D5 S4 modulus', abs(1 + 3j * 0.2), np.sqrt(1 + 9 * 0.04))

a_, b_, c_, d_, x1_, x2_, y1_, y2_ = sp.symbols('a_ b_ c_ d_ x1_ x2_ y1_ y2_')
Wdot = ((a_ * x1_ + b_ * x2_) * y2_ + x1_ * (c_ * y1_ + d_ * y2_)
        - (c_ * x1_ + d_ * x2_) * y1_ - x2_ * (a_ * y1_ + b_ * y2_))
c.exact('D2 go further: area rate equals trace times area', sp.expand(Wdot - (a_ + d_) * (x1_ * y2_ - x2_ * y1_)), 0)

# ==== Day 6 checkpoint and teaching guide ====
# Day 6 (a): A = diag(-2, 1)
d6_A = sp.Matrix([[-2, 0], [0, 1]])
E('D6 (a) eigenvalues', sym_eigs(d6_A), [-2, 1])
E('D6 (a) eigenvectors', [d6_A * sp.Matrix([1, 0]), d6_A * sp.Matrix([0, 1])] and (d6_A * sp.Matrix([1, 0])).col_join(d6_A * sp.Matrix([0, 1])), [-2, 0, 0, 1])
E('D6 (a) trace and determinant', [d6_A.trace(), d6_A.det()], [-1, -2])
c.close('D6 (a) entries at t = 10', [np.exp(-20), 0.001 * np.exp(10)], [2.0611536e-9, 22.026466], 1e-6)
c.true('D6 (a) quoted rounding', abs(np.exp(-20) - 2.1e-9) < 0.05e-9 and abs(0.001 * np.exp(10) - 22.0) < 0.05)
c.true('D6 Check (a) unstable', max(np.linalg.eigvals([[-2, 0], [0, 1]]).real) > 0)
# (b)
d6_B = np.diag([0.5, -1.2])
c.close('D6 (b) eigenvalues and sizes', sorted(np.abs(np.linalg.eigvals(d6_B))), [0.5, 1.2])
c.close('D6 (b) orbit from (0,1)', [(np.linalg.matrix_power(d6_B, d6_k) @ [0, 1])[1] for d6_k in range(4)], [1, -1.2, 1.44, -1.728])
c.close('D6 (b) tenth power values', [(-1.2)**10, 0.5**10], [6.19, 0.00098], 4e-3)
# (c)
d6_h = sp.symbols('d6_h', real=True)
E('D6 (c) Euler step factor', sp.expand(1 + d6_h * (-10)), 1 - 10 * d6_h)
c.true('D6 (c) stable set is 0 < h < 0.2', all((abs(1 - 10 * d6_k / 1000) < 1 - 1e-12) == (0 < d6_k < 200) for d6_k in range(-100, 401)))
c.close('D6 (c) factors in the table', [1 - 10 * d6_v for d6_v in (0.05, 0.1, 0.15, 0.2, 0.25)], [0.5, 0, -0.5, -1, -1.5])
c.close('D6 (c) exact factors in the table', [np.exp(-10 * d6_v) for d6_v in (0.05, 0.1, 0.15, 0.2, 0.25)], [0.607, 0.368, 0.223, 0.135, 0.082], 4e-3)
c.close('D6 (c) exact value at h = 0.1 is x0 / e', np.exp(-1), 0.367879, 1e-5)
# Figure 7.11: disc |lambda + 4| < 4 for h = 0.25
d6_pts = [-3, -6, -1 + 3j, -1 + 5.2j]
c.true('D6 fig disc test is the circle of centre -4 radius 4', all((abs(1 + 0.25 * d6_z) < 1) == (abs(d6_z + 4) < 4) for d6_z in d6_pts + [-10]))
c.true('D6 fig a, b inside and c, d, -10 outside', [abs(1 + 0.25 * d6_z) < 1 for d6_z in d6_pts + [-10]] == [True, True, False, False, False])
c.true('D6 fig all four points decay exactly', all(complex(d6_z).real < 0 for d6_z in d6_pts))
c.close('D6 fig step limits of c and d', [-2 * complex(d6_z).real / abs(d6_z)**2 for d6_z in d6_pts[2:]], [0.2, 0.0713], 1e-3)
# (d)
d6_M = sp.Matrix([[0, 1], [-4, 0]])
E('D6 (d) eigenvalues', sym_eigs(d6_M), [-2 * sp.I, 2 * sp.I])
d6_C1, d6_C2 = sp.symbols('d6_C1 d6_C2')
d6_y = d6_C1 * sp.cos(2 * t) + d6_C2 * sp.sin(2 * t)
E('D6 (d) general solution', sp.simplify(d6_y.diff(t, 2) + 4 * d6_y), 0)
E('D6 (d) conserved quantity', sp.simplify((4 * d6_y**2 + d6_y.diff(t)**2).diff(t)), 0)
c.close('D6 (d) Euler modulus', [abs(np.linalg.eigvals(np.eye(2) + d6_v * np.array([[0, 1], [-4, 0]])))[0] for d6_v in (0.01, 0.3)],
        [np.sqrt(1 + 4 * d6_v**2) for d6_v in (0.01, 0.3)])
# Retry problems
d6_Ra = sp.Matrix([[-3, 2], [2, -1]])
c.exact('D6 retry (a) determinant', d6_Ra.det(), -1)
E('D6 retry (a) eigenvalues', sym_eigs(d6_Ra), [-2 - sp.sqrt(5), -2 + sp.sqrt(5)])
c.close('D6 retry (b)', sorted(np.linalg.eigvals([[0.9, 1], [0, -0.7]]).real), [-0.7, 0.9])
c.close('D6 retry (c) limit', 2 / 25, 0.08)
E('D6 retry (d)', sym_eigs([[0, 1], [-9, 0]]), [-3 * sp.I, 3 * sp.I])
# Bridge problem
d6_K = sp.Matrix([[-13, 12], [12, -13]])
E('D6 bridge trace and determinant', [d6_K.trace(), d6_K.det()], [-26, 25])
E('D6 bridge eigenvalues', sym_eigs(d6_K), [-25, -1])
E('D6 bridge eigenvectors', (d6_K * sp.Matrix([1, 1])).col_join(d6_K * sp.Matrix([1, -1])), [-1, -1, -25, 25])
d6_x = sp.exp(-t) * sp.Matrix([1, 1]) + sp.exp(-25 * t) * sp.Matrix([1, -1])
E('D6 bridge solution', (d6_x.diff(t) - d6_K * d6_x).applyfunc(sp.simplify), [0, 0])
E('D6 bridge start', d6_x.subs(t, 0), [2, 0])
d6_Kn = np.array([[-13.0, 12.0], [12.0, -13.0]])
d6_rho = lambda h_: max(abs(np.linalg.eigvals(np.eye(2) + h_ * d6_Kn)))
c.true('D6 bridge stable step range', d6_rho(0.0799) < 1 < d6_rho(0.0801) and d6_rho(1e-4) < 1)
c.close('D6 bridge factors h=0.1', sorted(np.linalg.eigvals(np.eye(2) + 0.1 * d6_Kn).real), [-1.5, 0.9])
d6_x10 = np.linalg.matrix_power(np.eye(2) + 0.1 * d6_Kn, 10) @ [2.0, 0.0]
c.close('D6 bridge x10', d6_x10, [58.01, -57.32], 2e-4)
c.close('D6 bridge powers', [0.9**10, (-1.5)**10], [0.3487, 57.67], 1e-3)
c.close('D6 bridge exact x(1)', [np.exp(-1) + np.exp(-25), np.exp(-1) - np.exp(-25)], [0.3679, 0.3679], 1e-4)
c.close('D6 bridge factors h=0.05', sorted(np.linalg.eigvals(np.eye(2) + 0.05 * d6_Kn).real), [-0.25, 0.95])
d6_x20 = np.linalg.matrix_power(np.eye(2) + 0.05 * d6_Kn, 20) @ [2.0, 0.0]
c.close('D6 bridge x20', d6_x20, [0.3585, 0.3585], 2e-4)
c.true('D6 bridge fast part below 1e-12', 0.25**20 < 1e-12)
c.close('D6 bridge error at t=1', np.exp(-1) - 0.95**20, 0.0094, 2e-3)
c.true('D6 bridge one-step bound', 0 < np.exp(-0.05) - 0.95 <= 0.05**2 / 2 and abs(0.05**2 / 2 - 0.00125) < 1e-15)
c.close('D6 bridge global bounds', [0.05 / 2 * (np.e - 1), 20 * 0.00125], [0.043, 0.025], 2e-3)
c.true('D6 bridge error within both bounds', np.exp(-1) - 0.95**20 <= 0.025 <= 0.05 / 2 * (np.e - 1))
c.close('D6 bridge singular values and condition number', list(np.linalg.svd(d6_Kn)[1]) + [np.linalg.cond(d6_Kn)], [25, 1, 25])
c.close('D6 bridge steps per time constant', 1 / (2 / 25), 12.5)
# Cumulative review
c.close('D6 R1 modulus and argument', [abs(0.6 + 0.8j), np.arctan(4 / 3), np.angle(0.6 + 0.8j)], [1, 0.927, 0.927], 4e-4)
c.close('D6 R2 elimination', np.linalg.solve([[2, 1], [1, 3]], [5, 10]), [1, 3])
E('D6 R3 fifth power', sp.Matrix([[2, 1], [1, 2]])**5 * sp.Matrix([1, 0]), [122, 121])
E('D6 R3 eigenvalues', sym_eigs([[2, 1], [1, 2]]), [1, 3])
E('D6 R4 cubic Taylor value', sum(sp.Rational(-1, 2)**d6_k / sp.factorial(d6_k) for d6_k in range(4)), R(29, 48))
c.close('D6 R4 numbers', [29 / 48, 0.5**4 / 24, np.exp(-0.5) - 29 / 48], [0.60417, 0.0026, 0.0024], 2e-2)
c.close('D6 R4 bound', 0.5**4 / 24, 1 / 384)
c.true('D6 R4 error within bound', abs(np.exp(-0.5) - 29 / 48) <= 1 / 384)
d6_s1 = 0.0 + 0.5 / 2 * (0.0**2 + 0.5**2)
d6_s2 = d6_s1 + 0.5 / 2 * (0.5**2 + 1.0**2)
c.close('D6 R5 Heun steps', [d6_s1, d6_s2 - d6_s1, d6_s2], [0.0625, 0.3125, 0.375])
c.close('D6 R5 error', [d6_s2 - 1 / 3, 1 / 24], [1 / 24, 0.042], 1e-2)
d6_u1, d6_u2 = sp.symbols('d6_u1 d6_u2')
d6_H = sp.hessian(d6_u1**2 + d6_u1 * d6_u2 + d6_u2**2, (d6_u1, d6_u2))
E('D6 R6 Hessian', d6_H, sp.Matrix([[2, 1], [1, 2]]))
c.true('D6 R6 Euler range is 0 < h < 2/3', all((max(abs(np.linalg.eigvals(np.eye(2) - d6_v * np.array([[2.0, 1.0], [1.0, 2.0]])))) < 1) == (d6_v < 2 / 3)
                                             for d6_v in (0.001, 0.3, 0.66, 0.667, 0.9)))
c.close('D6 R7 log-sum-exp', 802 + np.log1p(np.exp(-2)), 802.1269, 1e-7)
c.true('D6 R7 exp(800) overflows double precision', 800 > np.log(np.finfo(float).max))
c.true('D6 marking scheme adds up', 4 + 4 + 8 + 4 == 20 and (2 + 1 + 1, 1 + 1 + 1 + 1, 1 + 2 + 2 + 2 + 1, 1 + 1 + 1 + 1) == (4, 4, 8, 4))
c.true('D6 thresholds', [3 * d6_m / 4 for d6_m in (4, 4, 8, 4)] == [3, 3, 6, 3] and [d6_m / 2 for d6_m in (4, 4, 8, 4)] == [2, 2, 4, 2] and 3 * 20 / 4 == 15)

# Teaching guide: prerequisite check
E('TG Q1 derivative 1', sp.exp(-3 * t).diff(t), -3 * sp.exp(-3 * t))
E('TG Q1 derivative 2', (sp.exp(-2 * t) * sp.cos(t)).diff(t), -sp.exp(-2 * t) * (2 * sp.cos(t) + sp.sin(t)))
c.close('TG Q2 roots', sorted(np.roots([1, 2, 5]), key=lambda z_: z_.imag), [-1 - 2j, -1 + 2j])
E('TG Q3 eigenvalues', sym_eigs([[4, 1], [2, 3]]), [2, 5])
E('TG Q3 eigenvectors', (sp.Matrix([[4, 1], [2, 3]]) * sp.Matrix([1, 1])).col_join(sp.Matrix([[4, 1], [2, 3]]) * sp.Matrix([1, -2])), [5, 5, 2, -4])
c.close('TG Q4 estimate', [1 + 0.1 + 0.1**2 / 2, np.exp(0.1)], [1.105, 1.10517], 1e-5)
c.close('TG Q5 modulus', [abs(0.6 + 0.9j), np.sqrt(1.17)], [1.082, 1.082], 4e-4)
# exit tickets
c.close('TG day 1 halving time', np.log(2) / 4, 0.173, 2e-3)
E('TG day 2 eigenvalues', sym_eigs([[0, 1], [-6, -5]]), [-3, -2])
E('TG day 2 trace and determinant', [sp.Matrix([[0, 1], [-6, -5]]).trace(), sp.Matrix([[0, 1], [-6, -5]]).det()], [-5, 6])
tg_J = sp.Matrix([[2, 1], [0, 2]])
tg_e = sp.exp(2 * t) * sp.Matrix([[1, t], [0, 1]])
E('TG day 3 exponential', (tg_e.diff(t) - tg_J * tg_e).applyfunc(sp.simplify), sp.zeros(2, 2))
E('TG day 3 start', tg_e.subs(t, 0), sp.eye(2))
c.close('TG day 4 fixed point', 2 / (1 - 0.8), 10)
c.close('TG day 5 limit', 2 / 4, 0.5)
c.close('TG video minutes days 1, 2, 5', [8 + 14 + 12 + 15, 30 + 12, 9 + 21 + 18], [49, 42, 48])
c.true('TG saddle for tau -1, det -2', min(np.roots([1, 1, -2]).real) < 0 < max(np.roots([1, 1, -2]).real))
c.close('TG step limit for -1+7i', 2 / abs(-1 + 7j)**2, 0.04)

# ==== Reference sheet and computational lab ====
import os as lab_os, re as lab_re, subprocess as lab_sub, sys as lab_sys
from _check import same_output
ref_a, ref_b = sp.symbols('ref_a ref_b', real=True)
ref_rot = sp.exp(ref_a * t) * sp.Matrix([[sp.cos(ref_b * t), -sp.sin(ref_b * t)], [sp.sin(ref_b * t), sp.cos(ref_b * t)]])
E('REF rotation exponential solves X\' = AX', (ref_rot.diff(t) - sp.Matrix([[ref_a, -ref_b], [ref_b, ref_a]]) * ref_rot).applyfunc(sp.simplify), sp.zeros(2, 2))
E('REF rotation exponential start', ref_rot.subs(t, 0), sp.eye(2))
ref_z = sp.symbols('ref_z', real=True)
ref_rk = 1 + ref_z + ref_z**2 / 2 + ref_z**3 / 6 + ref_z**4 / 24
ref_end = min(float(ref_r) for ref_r in sp.Poly(ref_rk - 1, ref_z).nroots() if ref_r.is_real)
c.close('REF RK4 real-axis limit', -ref_end, 2.785, 3e-4)
c.true('REF RK4 stable on the whole interval up to it', all(abs(float(ref_rk.subs(ref_z, ref_end * ref_k / 200))) < 1 for ref_k in range(1, 200)))
c.true('REF companion stable exactly when b, c > 0', all((max(np.roots([1, ref_p, ref_q]).real) < -1e-9) == (ref_p > 0 and ref_q > 0)
                                                       for ref_p in range(-3, 4) for ref_q in range(-3, 4)))
ref_k = sp.symbols('ref_k', integer=True, nonnegative=True)
ref_s = ref_b / (1 - ref_a)
ref_seq = ref_s + ref_a**ref_k * (ref_b - ref_s)
E('REF affine formula', sp.simplify(ref_seq.subs(ref_k, ref_k + 1) - ref_a * ref_seq - ref_b), 0)

lab_path = lab_os.path.join(lab_os.path.dirname(lab_os.path.dirname(lab_os.path.dirname(lab_os.path.abspath(__file__)))),
                            'docs', 'weeks', 'week-07-ordinary-differential-equations-and-difference-equations', 'lab.md')
lab_text = open(lab_path, encoding='utf8').read()
lab_codes = lab_re.findall(r'```python\n(.*?)```', lab_text, flags=lab_re.S)
lab_wants = lab_re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', lab_text, flags=lab_re.S)
c.true('LAB six labs with code and expected output', len(lab_codes) == 6 and len(lab_wants) == 6)
lab_outs = []
for lab_k, (lab_code, lab_want) in enumerate(zip(lab_codes, lab_wants), 1):
    lab_got = lab_sub.run([lab_sys.executable, '-c', lab_code], capture_output=True, text=True, timeout=60, cwd='/tmp').stdout
    lab_outs.append(lab_got)
    c.true('LAB %d output matches the Expected output block' % lab_k, same_output(lab_got, lab_want)[0])
# Lab 1: exact solution, orders, bound more than eleven times the error
lab_sol = 2 * sp.atan(sp.tan(R(1, 2)) * sp.exp(t))
c.true('LAB1 exact solution', all(abs(sp.N((lab_sol.diff(t) - sp.sin(lab_sol)).subs(t, lab_v), 30)) < 1e-20 for lab_v in (0, R(1, 2), 1, 2))
       and abs(sp.N(lab_sol.subs(t, 0) - 1, 30)) < 1e-20)
lab_rows = [(float(lab_m.group(1)), float(lab_m.group(2))) for lab_m in lab_re.finditer(r'error (\S+)\s+bound (\S+)', lab_outs[0])]
c.true('LAB1 bound over error above eleven', len(lab_rows) == 5 and all(lab_bd / lab_er > 11 for lab_er, lab_bd in lab_rows))
c.true('LAB1 ratios near 2, local ratios near 4', all(abs(lab_rows[lab_i][0] / lab_rows[lab_i + 1][0] - 2) < 0.05 for lab_i in range(4))
       and all(abs(float(lab_v) - 4) < 0.1 for lab_v in lab_re.findall(r'ratios: (\S+) and (\S+)', lab_outs[0])[0]))
# Lab 2: ratios approach 2, 4, 2 and 16
lab_last = [float(lab_line.split()[-1]) for lab_line in lab_outs[1].splitlines() if 'ratios' in lab_line]
c.close('LAB2 last ratios', lab_last, [2, 4, 2, 16], 5e-2)
lab_z = sp.symbols('lab_z')
E('LAB2 end-slope factor', sp.expand(1 + lab_z * (1 + lab_z)), 1 + lab_z + lab_z**2)
# Lab 3: all agree, counts add to 2000, saddles most common, a tight tolerance misreads three
c.true('LAB3 full agreement', lab_outs[2].count('2000 of 2000') == 2)
lab_counts = {lab_m.group(1).strip(): int(lab_m.group(2)) for lab_m in lab_re.finditer(r'^  ([a-z ]+?)\s+(\d+)$', lab_outs[2], flags=lab_re.M)}
c.true('LAB3 counts', sum(lab_counts.values()) == 2000 and max(lab_counts, key=lab_counts.get) == 'saddle' and lab_counts['saddle'] > 3 * lab_counts['stable spiral'])
lab_ns = {}
exec(lab_codes[2].split('rng = ')[0], lab_ns)
lab_mats = np.random.default_rng(7).integers(-4, 5, size=(2000, 2, 2))
for lab_tol, lab_bad in ((1e-8, 3), (1e-12, 3), (1e-4, 0)):
    c.true('LAB3 tolerance %g misreads %d' % (lab_tol, lab_bad),
           sum(lab_ns['by_trace_det'](*[int(lab_v) for lab_v in lab_A.ravel()]) != lab_ns['by_eigenvalues'](lab_A, lab_tol) for lab_A in lab_mats) == lab_bad)
# Lab 4: the series fails at t = 12 for any number of terms; defective formula
exec(lab_codes[3].split('A = np.array')[0], lab_ns)
lab_W = np.array([[-6.0, 4.0], [-3.0, 1.0]])
lab_true = expm(lab_W * 12.0)
c.true('LAB4 series fails at t = 12 with 100, 200 and 400 terms',
       all(np.linalg.norm(lab_ns['series'](lab_W, 12.0, lab_n) - lab_true) > np.linalg.norm(lab_true) for lab_n in (100, 200, 400)))
c.close('LAB4 defective matrix', expm(0.5 * np.array([[-5.0, 4.0], [-1.0, -1.0]])), [[0, 0.44626], [-0.11157, 0.44626]], 2e-5)
# Lab 5: sizes of the eigenvalues, growth before decay, fixed point
c.close('LAB5 largest sizes', [abs(0.5 + 0.6j), abs(0.6 + 0.9j)], [0.781, 1.082], 1e-3)
c.close('LAB5 third matrix eigenvalues', sorted(np.linalg.eigvals([[0.9, 5.0], [0.0, 0.8]]).real), [0.8, 0.9])
c.true('LAB5 rises more than tenfold', np.linalg.norm(np.linalg.matrix_power(np.array([[0.9, 5.0], [0.0, 0.8]]), 5) @ [0, 1]) > 10)
E('LAB5 fixed point', (sp.eye(2) - sp.Matrix([[R(7, 10), R(1, 5)], [R(3, 10), R(1, 5)]])).solve(sp.Matrix([1, 2])), [R(20, 3), 5])
c.close('LAB5 larger eigenvalue', max(np.linalg.eigvals([[0.7, 0.2], [0.3, 0.2]]).real), 0.8)
# Lab 6: predictions, 100 revolutions, factors
c.close('LAB6 predictions', [(1 + lab_h_**2)**(int(round(2 * np.pi / lab_h_)) / 2) for lab_h_ in (0.1, 0.01, 0.001)], [1.36812, 1.03190, 1.00315], 1e-5)
c.close('LAB6 100 revolutions', (1 + 1e-6)**(628319 / 2), 1.3691, 1e-4)
c.true('LAB6 RK4 just below one, Heun above', abs(1 + 0.1j - 0.005 - 0.001j / 6 + 0.0001 / 24) < 1 < abs(1 + 0.1j - 0.005))

c.done()
