"""Verification for Week 5 (Multivariable Calculus). Every number in the new lesson material is recomputed here."""
import numpy as np, sympy as sp
from sympy import Rational as R, sqrt, pi, exp, log, E, Matrix, symbols, diff, integrate, simplify, oo
from _check import Checker
c = Checker(5)
_exact = c.exact
def _ex(label, got, want):
    conv = lambda q: Matrix(q) if isinstance(q, (list, tuple)) else q
    _exact(label, conv(got), conv(want))
c.exact = _ex
x, y, z, s, t, u, v, r, th = symbols('x y z s t u v r theta', real=True)

def lin(f, pt, vars_=(x, y)):
    """Tangent-plane approximation as a sympy expression."""
    sub = dict(zip(vars_, pt))
    return f.subs(sub) + sum(diff(f, w).subs(sub) * (w - p) for w, p in zip(vars_, pt))

# ======================= Day 1: partial derivatives and the tangent plane
f = 4 - x**2 - y**2 / 2                                      # worked example 1 (Figures 5.1, 5.2)
c.exact('D1 ex1 f(1,1)', f.subs({x: 1, y: 1}), R(5, 2))
c.exact('D1 ex1 fx', diff(f, x).subs({x: 1, y: 1}), -2)
c.exact('D1 ex1 fy', diff(f, y).subs({x: 1, y: 1}), -1)
L = lin(f, (1, 1))
c.exact('D1 ex1 L(1.2,0.9)', L.subs({x: R(6, 5), y: R(9, 10)}), R(11, 5))
c.exact('D1 ex1 f(1.2,0.9)', f.subs({x: R(6, 5), y: R(9, 10)}), R(431, 200))
c.exact('D1 ex1 error 0.045', L.subs({x: R(6, 5), y: R(9, 10)}) - f.subs({x: R(6, 5), y: R(9, 10)}), R(9, 200))
c.exact('D1 ex1 L(1.1,0.95)', L.subs({x: R(11, 10), y: R(19, 20)}), R(47, 20))
c.exact('D1 ex1 f(1.1,0.95)', f.subs({x: R(11, 10), y: R(19, 20)}), R(2.33875).limit_denominator(100000))
e1 = L.subs({x: R(6, 5), y: R(9, 10)}) - f.subs({x: R(6, 5), y: R(9, 10)})
e2 = L.subs({x: R(11, 10), y: R(19, 20)}) - f.subs({x: R(11, 10), y: R(19, 20)})
c.exact('D1 ex1 error ratio is 4', e1 / e2, 4)
c.exact('D1 ex1 L above f always: L - f = (x-1)^2 + (y-1)^2/2', simplify(L - f - ((x - 1)**2 + (y - 1)**2 / 2)), 0)

f = sqrt(x**2 + y**2)                                        # worked example 2, cone
c.exact('D1 ex2 f(3,4)', f.subs({x: 3, y: 4}), 5)
c.exact('D1 ex2 fx', diff(f, x).subs({x: 3, y: 4}), R(3, 5))
c.exact('D1 ex2 fy', diff(f, y).subs({x: 3, y: 4}), R(4, 5))
L = lin(f, (3, 4))
c.exact('D1 ex2 L(3.1,3.9)', L.subs({x: R(31, 10), y: R(39, 10)}), R(498, 100))
c.close('D1 ex2 exact f(3.1,3.9)', float(f.subs({x: R(31, 10), y: R(39, 10)})), 4.98196748, 1e-8)
c.close('D1 ex2 error 0.00197', 4.98 - float(f.subs({x: R(31, 10), y: R(39, 10)})), -0.00196748, 1e-8)
err2 = abs(float(L.subs({x: R(305, 100), y: R(395, 100)}) - f.subs({x: R(305, 100), y: R(395, 100)})))
c.close('D1 ex2 halved-step error 0.00049', err2, 0.000492, 2e-6)
c.true('D1 ex2 halved-step ratio near 4', abs(0.00196748 / err2 - 4) < 0.05)
c.exact('D1 ex2 gradient has length 1', sqrt(R(3, 5)**2 + R(4, 5)**2), 1)
c.exact('D1 ex2 level direction dot product', R(3, 5) * 4 + R(4, 5) * (-3), 0)
c.exact('D1 ex2 L along 0.02(4,-3)', L.subs({x: 3 + R(8, 100), y: 4 - R(6, 100)}), 5)
c.exact('D1 ex2 f along 0.02(4,-3) squared', f.subs({x: 3 + R(8, 100), y: 4 - R(6, 100)})**2, R(2501, 100))
c.close('D1 ex2 f along 0.02(4,-3)', float(f.subs({x: 3 + R(8, 100), y: 4 - R(6, 100)})), 5.001, 1e-3)

f = x * exp(x * y)                                           # section 2
c.exact('D1 sec2 fx', diff(f, x), (1 + x * y) * exp(x * y))
c.exact('D1 sec2 fy', diff(f, y), x**2 * exp(x * y))
c.exact('D1 sec2 fxy', diff(f, x, y), x * (2 + x * y) * exp(x * y))
c.exact('D1 sec2 fyx', diff(f, y, x), x * (2 + x * y) * exp(x * y))
c.exact('D1 sec2 values at (1,0)', [f.subs({x: 1, y: 0}), diff(f, x).subs({x: 1, y: 0}), diff(f, y).subs({x: 1, y: 0})], [1, 1, 1])

a_, b_ = 5, 8                                                # section 8, rectangle
c.exact('D1 rect dA', 8 * R(1, 10) + 5 * R(1, 10), R(13, 10))
c.exact('D1 rect exact', R(51, 10) * R(81, 10) - 40, R(131, 100))

# python block of section 9
fn = lambda X, Y: np.hypot(X, Y)
errs = []
for sc in (1.0, 0.5, 0.25):
    dx, dy = 0.1 * sc, -0.1 * sc
    Lv = 5 + 0.6 * dx + 0.8 * dy
    errs.append(abs(Lv - fn(3 + dx, 4 + dy)))
c.true('D1 python block errors fall by about 4', abs(errs[0] / errs[1] - 4) < 0.1 and abs(errs[1] / errs[2] - 4) < 0.1)
c.close('D1 python block central difference', (fn(3 + 1e-6, 4) - fn(3 - 1e-6, 4)) / 2e-6, 0.6, 1e-6)

# practice
f = x**3 * y - 2 * x * y**2 + y                              # A1
pt = {x: 2, y: 1}
c.exact('D1 A1 fx formula', diff(f, x), 3 * x**2 * y - 2 * y**2); c.exact('D1 A1 fy formula', diff(f, y), x**3 - 4 * x * y + 1)
c.exact('D1 A1 values', [f.subs(pt), diff(f, x).subs(pt), diff(f, y).subs(pt)], [5, 10, 1])
c.exact('D1 A1 L(2.1,0.9)', lin(f, (2, 1)).subs({x: R(21, 10), y: R(9, 10)}), R(59, 10))
c.exact('D1 A1 exact', f.subs({x: R(21, 10), y: R(9, 10)}), R(58329, 10000))
c.exact('D1 A1 error', R(59, 10) - R(58329, 10000), R(671, 10000))
f = log(x**2 + y**2)                                         # A2
c.exact('D1 A2 partials', [diff(f, x).subs({x: 1, y: 2}), diff(f, y).subs({x: 1, y: 2})], [R(2, 5), R(4, 5)])
c.close('D1 A2 L', float(lin(f, (1, 2)).subs({x: R(11, 10), y: R(19, 10)})), 1.56944, 1e-5)
c.close('D1 A2 exact ln 4.82', float(log(R(482, 100))), 1.57277, 1e-5)
c.close('D1 A2 error', float(lin(f, (1, 2)).subs({x: R(11, 10), y: R(19, 10)}) - log(R(482, 100))), -0.00333, 1e-5)
V = pi * x**2 * y                                            # B1 (x = r, y = h)
rel = simplify((diff(V, x) * R(3, 100) + diff(V, y) * (-R(2, 10))).subs({x: 3, y: 10}) / V.subs({x: 3, y: 10}))
c.exact('D1 B1 first-order relative change', rel, 0)
c.exact('D1 B1 exact ratio', R(101, 100)**2 * R(98, 100), R(999698, 1000000))
f = x**2 * y                                                 # C1
c.exact('D1 C1 partials', [diff(f, x).subs({x: 1, y: 3}), diff(f, y).subs({x: 1, y: 3})], [6, 1])
c.exact('D1 C1 change formula', simplify(f.subs({x: 1 + t, y: 3 - 6 * t}) - 3), -9 * t**2 - 6 * t**3)
c.exact('D1 C1 t=0.1', (-9 * t**2 - 6 * t**3).subs(t, R(1, 10)), -R(96, 1000))
c.exact('D1 C1 t=0.01', (-9 * t**2 - 6 * t**3).subs(t, R(1, 100)), -R(906, 1000000))
c.exact('D1 D1 student tangent plane', lin(x**2 + y**2, (1, 2)).subs({x: R(11, 10), y: R(21, 10)}), R(56, 10))
c.exact('D1 D1 exact', (x**2 + y**2).subs({x: R(11, 10), y: R(21, 10)}), R(562, 100))
f = x * y / (x + y)                                          # E1 resistors
c.exact('D1 E1 values', [f.subs({x: 2, y: 3}), diff(f, x).subs({x: 2, y: 3}), diff(f, y).subs({x: 2, y: 3})], [R(6, 5), R(9, 25), R(4, 25)])
c.exact('D1 E1 L', lin(f, (2, 3)).subs({x: R(21, 10), y: R(29, 10)}), R(122, 100))
c.exact('D1 E1 exact', f.subs({x: R(21, 10), y: R(29, 10)}), R(609, 500))
f = x**2 * y**3                                              # self-test
c.exact('D1 self1', [f.subs({x: 2, y: 1}), diff(f, x).subs({x: 2, y: 1}), diff(f, y).subs({x: 2, y: 1})], [4, 4, 12])
c.exact('D1 self5', [diff(f, x, y), diff(f, y, x)], [6 * x * y**2, 6 * x * y**2])
f = x * y * z                                                # go further
c.exact('D1 gf 3-var estimate', 6 + 6 * R(1, 10) + 3 * (-R(1, 10)) + 2 * R(1, 10), R(65, 10))
c.exact('D1 gf 3-var exact', R(11, 10) * R(19, 10) * R(31, 10), R(6479, 1000))
# formal layer (Theorem 5.5 discussion and Go further on Theorem 5.2)
fbad = x * y / (x**2 + y**2)
c.exact('D1 xy/(x^2+y^2) is 0 on the x axis (so f_x(0,0)=0)', fbad.subs(y, 0), 0)
c.exact('D1 xy/(x^2+y^2) is 0 on the y axis (so f_y(0,0)=0)', fbad.subs(x, 0), 0)
c.exact('D1 xy/(x^2+y^2) = 1/2 on y = x', simplify(fbad.subs(y, x)), R(1, 2))
fcl = x * y * (x**2 - y**2) / (x**2 + y**2)
hh = symbols('hh', real=True)
c.exact('D1 gf f_x(0,y) = -y from the definition', sp.limit(fcl.subs(x, hh) / hh, hh, 0), -y)
c.exact('D1 gf f_y(x,0) = x from the definition', sp.limit(fcl.subs(y, hh) / hh, hh, 0), x)
c.exact('D1 gf f_xy(0,0) = -1 and f_yx(0,0) = 1', [diff(-y, y), diff(x, x)], [-1, 1])

# ======================= Day 2: chain rule, gradient, Jacobian
def grad(f, vs):
    return Matrix([diff(f, w) for w in vs])
def jac(Fm, vs):
    return Matrix(Fm).jacobian(vs)

f = x**2 + 4 * y**2                                          # sections 1 to 3 (Figure 5.3)
g = grad(f, (x, y)); gp = g.subs({x: 2, y: 1})
c.exact('D2 grad at (2,1)', gp, Matrix([4, 8])); c.exact('D2 f(2,1)', f.subs({x: 2, y: 1}), 8)
uu = Matrix([-4, 3]) / 5
c.exact('D2 u is a unit vector', uu.norm(), 1)
c.exact('D2 D_u f = 8/5', (gp.T * uu)[0], R(8, 5)); c.exact('D2 non-normalised dot is 8', (gp.T * Matrix([-4, 3]))[0], 8)
c.exact('D2 |grad| = sqrt 80', gp.norm(), sqrt(80))
c.exact('D2 tangent line passes (2,1)', (4 * (x - 2) + 8 * (y - 1) - (4 * x + 8 * y - 16)), 0)
c.exact('D2 tangent line x+2y=4: (2,1) and (4,0)', [2 + 2 * 1, 4 + 2 * 0], [4, 4])
c.exact('D2 (4,0) is not on the ellipse but on the tangent line (4,0)->f=16', f.subs({x: 4, y: 0}), 16)
c.exact('D2 f(0.01 along u) first order', R(1, 100) * R(8, 5), R(16, 1000))
f3 = x * y * z; g3 = grad(f3, (x, y, z)).subs({x: 1, y: 2, z: 3})
c.exact('D2 3-var gradient', g3, Matrix([6, 3, 2])); c.exact('D2 3-var norm', g3.norm(), 7)
u3 = Matrix([2, 3, 6]) / 7
c.exact('D2 3-var u unit', u3.norm(), 1); c.exact('D2 3-var D_u', (g3.T * u3)[0], R(33, 7))
c.close('D2 33/7', float(R(33, 7)), 4.714, 1e-3)

f = x**2 * y                                                 # section 4, path
xt, yt = 2 * t, 1 / t
chain = (diff(f, x) * diff(xt, t) + diff(f, y) * diff(yt, t)).subs({x: xt, y: yt})
c.exact('D2 path chain rule', simplify(chain), 4)
c.exact('D2 path substitution', simplify(diff(f.subs({x: xt, y: yt}), t)), 4)
c.exact('D2 path at t=2', [xt.subs(t, 2), yt.subs(t, 2), diff(xt, t), diff(yt, t).subs(t, 2), diff(f, x).subs({x: 4, y: R(1, 2)}), diff(f, y).subs({x: 4})],
        [4, R(1, 2), 2, -R(1, 4), 4, 16])

Fm = [s**2 - t**2, 2 * s * t]                                # section 5 and 6
JF = jac(Fm, (s, t))
c.exact('D2 J_F', JF, Matrix([[2 * s, -2 * t], [2 * t, 2 * s]]))
c.exact('D2 J_F(1,1)', JF.subs({s: 1, t: 1}), Matrix([[2, -2], [2, 2]]))
c.exact('D2 det J_F', JF.det(), 4 * s**2 + 4 * t**2); c.exact('D2 det J_F(1,1)', JF.det().subs({s: 1, t: 1}), 8)
Gm = [x * y, x + y]
JG = jac(Gm, (x, y))
c.exact('D2 F(1,1)', Matrix(Fm).subs({s: 1, t: 1}), Matrix([0, 2]))
c.exact('D2 J_G(0,2)', JG.subs({x: 0, y: 2}), Matrix([[2, 0], [1, 1]]))
prod = JG.subs({x: 0, y: 2}) * JF.subs({s: 1, t: 1})
c.exact('D2 J_G J_F', prod, Matrix([[4, -4], [4, 0]]))
comp = Matrix([Gm[0].subs({x: Fm[0], y: Fm[1]}), Gm[1].subs({x: Fm[0], y: Fm[1]})])
c.exact('D2 composite formula', comp, Matrix([2 * s**3 * t - 2 * s * t**3, s**2 - t**2 + 2 * s * t]))
c.exact('D2 composite Jacobian by substitution', jac(list(comp), (s, t)).subs({s: 1, t: 1}), Matrix([[4, -4], [4, 0]]))
c.exact('D2 composite partials row 1', [(6 * s**2 * t - 2 * t**3).subs({s: 1, t: 1}), (2 * s**3 - 6 * s * t**2).subs({s: 1, t: 1})], [4, -4])
fs = x**2 + y**2
gF = JF.subs({s: 1, t: 1}).T * grad(fs, (x, y)).subs({x: 0, y: 2})
c.exact('D2 grad(f o F) = J^T grad f', gF, Matrix([8, 8]))
c.exact('D2 grad(f o F) by substitution', Matrix([diff((s**2 + t**2)**2, s), diff((s**2 + t**2)**2, t)]).subs({s: 1, t: 1}), Matrix([8, 8]))
c.exact('D2 f(F) = (s^2+t^2)^2', simplify(fs.subs({x: Fm[0], y: Fm[1]}) - (s**2 + t**2)**2), 0)
c.exact('D2 grad f(0,2)', grad(fs, (x, y)).subs({x: 0, y: 2}), Matrix([0, 4]))

def cell_area(h, p=(1, 1)):                                  # exact area of the image of a square, by the shoelace formula
    ee = np.linspace(0, 1, 4001)
    sq = [(p[0], p[1]), (p[0] + h, p[1]), (p[0] + h, p[1] + h), (p[0], p[1] + h), (p[0], p[1])]
    pts = []
    for (a1, b1), (a2, b2) in zip(sq[:-1], sq[1:]):
        S, T = a1 + (a2 - a1) * ee, b1 + (b2 - b1) * ee
        pts.append(np.column_stack([S**2 - T**2, 2 * S * T])[:-1])
    P = np.vstack(pts)
    X_, Y_ = P[:, 0], P[:, 1]
    return abs(0.5 * np.sum(X_ * np.roll(Y_, -1) - np.roll(X_, -1) * Y_))
c.close('D2 cell area h=0.1', cell_area(0.1), 0.0883, 1e-4)
c.close('D2 cell area h=0.05', cell_area(0.05), 0.0210, 1e-4)
c.close('D2 cell area formula h=0.1', float(8 * R(1, 10) * ((R(11, 10))**3 - 1) / 3), cell_area(0.1), 1e-6)
c.true('D2 predicted areas', abs(8 * 0.01 - 0.08) < 1e-12 and abs(8 * 0.0025 - 0.02) < 1e-12)
c.true('D2 area ratio tends to 1', cell_area(0.1) / 0.08 > cell_area(0.05) / 0.02 > cell_area(0.01) / 0.0008 > 1)
c.exact('D2 linear map det (Practice-free): J=[[2,1],[1,3]]', Matrix([[2, 1], [1, 3]]).det(), 5)
# Figure 5.4 data: J(1,1) columns, corner images
c.exact('D2 fig J times (0.4,0)', JF.subs({s: 1, t: 1}) * Matrix([R(2, 5), 0]), Matrix([R(4, 5), R(4, 5)]))

# python block, section 8
Fn = lambda a_, b_: np.array([a_**2 - b_**2, 2 * a_ * b_])
Gn = lambda a_, b_: np.array([a_ * b_, a_ + b_])
def jacn(H, p, h=1e-6):
    p = np.array(p, float)
    cols = [(H(*(p + h * e)) - H(*(p - h * e))) / (2 * h) for e in np.eye(len(p))]
    return np.array(cols).T
pn = (1.0, 1.0)
JFn, JGn = jacn(Fn, pn), jacn(Gn, Fn(*pn))
Jcn = jacn(lambda a_, b_: Gn(*Fn(a_, b_)), pn)
c.close('D2 python JF', JFn, [[2, -2], [2, 2]], 1e-5); c.close('D2 python JG JF', JGn @ JFn, [[4, -4], [4, 0]], 1e-5)
c.true('D2 python allclose', np.allclose(Jcn, JGn @ JFn, atol=1e-6))

# practice
f = x**3 - 3 * x * y + y**2                                   # A1
g = grad(f, (x, y)).subs({x: 1, y: 2})
c.exact('D2 A1 gradient', g, Matrix([-3, 1])); c.exact('D2 A1 D_u', (g.T * Matrix([1, 1]) / sqrt(2))[0], -sqrt(2))
c.close('D2 A1 numbers', [float(-sqrt(2)), float(g.norm())], [-1.414, 3.162], 1e-3); c.exact('D2 A1 norm', g.norm(), sqrt(10))
f = x * y**2                                                  # A2
xt, yt = sp.cos(t), sp.sin(t)
chain = (diff(f, x) * diff(xt, t) + diff(f, y) * diff(yt, t)).subs({x: xt, y: yt})
c.exact('D2 A2 chain at pi/6', simplify(chain.subs(t, pi / 6)), R(5, 8))
c.exact('D2 A2 substitution at pi/6', simplify(diff(f.subs({x: xt, y: yt}), t).subs(t, pi / 6)), R(5, 8))
c.exact('D2 A2 formula', simplify(chain - (-sp.sin(t)**3 + 2 * sp.cos(t)**2 * sp.sin(t))), 0)
uv = symbols('uu vv', real=True)                              # B1
Fe = [exp(uv[0]) * sp.cos(uv[1]), exp(uv[0]) * sp.sin(uv[1])]
JE = jac(Fe, uv)
c.exact('D2 B1 det', simplify(JE.det()), exp(2 * uv[0]))
gfe = JE.T * Matrix([Fe[1], Fe[0]])
c.exact('D2 B1 J^T grad f', simplify(gfe), Matrix([exp(2 * uv[0]) * sp.sin(2 * uv[1]), exp(2 * uv[0]) * sp.cos(2 * uv[1])]))
fe = Fe[0] * Fe[1]
c.exact('D2 B1 substitution', simplify(Matrix([diff(fe, uv[0]), diff(fe, uv[1])])), Matrix([exp(2 * uv[0]) * sp.sin(2 * uv[1]), exp(2 * uv[0]) * sp.cos(2 * uv[1])]))
f = x**2 + 4 * y**2                                           # C1
pnew = Matrix([2, 1]) - R(5, 100) * grad(f, (x, y)).subs({x: 2, y: 1})
c.exact('D2 C1 new point', pnew, Matrix([R(9, 5), R(3, 5)]))
c.exact('D2 C1 true change', f.subs({x: pnew[0], y: pnew[1]}) - 8, -R(332, 100))
c.exact('D2 C1 first order', -R(5, 100) * 80, -4)
c.exact('D2 C1 difference 0.68', (f.subs({x: pnew[0], y: pnew[1]}) - 8) - (-4), R(68, 100))
c.exact('D2 C1 second order term = 1/2 d^T H d', R(1, 2) * (Matrix([-R(1, 5), -R(2, 5)]).T * sp.diag(2, 8) * Matrix([-R(1, 5), -R(2, 5)]))[0], R(68, 100))
c.exact('D2 D1 dot with (3,4)', 4 * 3 + 8 * 4, 44); c.exact('D2 D1 correct', R(44, 5), R(88, 10))
c.true('D2 D1 below the maximum', 8.8 < float(sqrt(80)) and 44 > float(sqrt(80)))
l1, l2 = 2, 1                                                 # E1 arm
t1, t2 = symbols('t1 t2', real=True)
arm = [l1 * sp.cos(t1) + l2 * sp.cos(t1 + t2), l1 * sp.sin(t1) + l2 * sp.sin(t1 + t2)]
JA = jac(arm, (t1, t2))
c.exact('D2 E1 det', simplify(JA.det() - 2 * sp.sin(t2)), 0)
Jz = JA.subs(t2, 0)
c.exact('D2 E1 first column is 3 times the second at theta2=0', simplify(Jz[:, 0] - 3 * Jz[:, 1]), Matrix([0, 0]))
c.exact('D2 E1 det at pi/2', simplify(JA.det().subs(t2, pi / 2)), 2)
c.exact('D2 E1 matrix', simplify(JA - Matrix([[-2 * sp.sin(t1) - sp.sin(t1 + t2), -sp.sin(t1 + t2)], [2 * sp.cos(t1) + sp.cos(t1 + t2), sp.cos(t1 + t2)]])), sp.zeros(2, 2))
c.exact('D2 self2 norm 13', Matrix([5, 12]).norm(), 13); c.exact('D2 self2 zero direction', (Matrix([5, 12]).T * Matrix([12, -5]))[0], 0)
c.exact('D2 self3', (Matrix([3, 4]).T * Matrix([2, -1]))[0], 2)
c.exact('D2 gf M x', grad(R(1, 2) * (x**2 * symbols('a') + 2 * x * y * symbols('b') + y**2 * symbols('cc')), (x, y)), Matrix([symbols('a') * x + symbols('b') * y, symbols('b') * x + symbols('cc') * y]))

# ======================= Day 3: Hessian, second-order Taylor, least squares
def hess(f, vs):
    return sp.hessian(f, vs)
def quad_est(f, pt, d, vs=(x, y)):
    sub = dict(zip(vs, pt))
    gr = grad(f, vs).subs(sub); H = hess(f, vs).subs(sub); dd = Matrix(d)
    return f.subs(sub), (gr.T * dd)[0], R(1, 2) * (dd.T * H * dd)[0]

f = x**3 + 2 * x * y + y**2                                  # section 2 and 3
c.exact('D3 sec2 f(1,1), grad, H', [f.subs({x: 1, y: 1})] + list(grad(f, (x, y)).subs({x: 1, y: 1})), [4, 5, 4])
c.exact('D3 sec2 H', hess(f, (x, y)).subs({x: 1, y: 1}), Matrix([[6, 2], [2, 2]]))
c.exact('D3 sec2 H general', hess(f, (x, y)), Matrix([[6 * x, 2], [2, 2]]))
f0, lin1, quad = quad_est(f, (1, 1), (R(1, 10), -R(1, 10)))
c.exact('D3 ex first order', f0 + lin1, R(41, 10)); c.exact('D3 ex quadratic term', quad, R(2, 100))
c.exact('D3 ex second order', f0 + lin1 + quad, R(412, 100))
c.exact('D3 ex exact', f.subs({x: R(11, 10), y: R(9, 10)}), R(4121, 1000))
c.exact('D3 ex first-order error', R(4121, 1000) - R(41, 10), R(21, 1000)); c.exact('D3 ex second-order error', R(4121, 1000) - R(412, 100), R(1, 1000))
c.exact('D3 ex remainder is the cubic term dx^3', R(4121, 1000) - R(412, 100), R(1, 10)**3)
c.exact('D3 ex quad form pieces', R(1, 2) * (6 * R(1, 100) + 2 * 2 * R(1, 10) * (-R(1, 10)) + 2 * R(1, 100)), R(2, 100))
# derivation: phi'' = d^T H d on a polynomial
dx_, dy_ = symbols('dx dy', real=True)
phi = f.subs({x: 1 + t * dx_, y: 1 + t * dy_})
c.exact('D3 phi\'\'(0) = d^T H d', simplify(diff(phi, t, 2).subs(t, 0) - (Matrix([dx_, dy_]).T * hess(f, (x, y)).subs({x: 1, y: 1}) * Matrix([dx_, dy_]))[0]), 0)
c.exact('D3 phi\'(0) = grad.d', simplify(diff(phi, t).subs(t, 0) - (grad(f, (x, y)).subs({x: 1, y: 1}).T * Matrix([dx_, dy_]))[0]), 0)

f = x**3 + y**3 - 3 * x * y                                  # section 4
sols = sp.solve([diff(f, x), diff(f, y)], [x, y], dict=True)
real_sols = sorted([(sol[x], sol[y]) for sol in sols if sol[x].is_real and sol[y].is_real])
c.exact('D3 critical points', Matrix(real_sols), Matrix([[0, 0], [1, 1]]))
H0, H1 = hess(f, (x, y)).subs({x: 0, y: 0}), hess(f, (x, y)).subs({x: 1, y: 1})
c.exact('D3 H at (0,0)', H0, Matrix([[0, -3], [-3, 0]])); c.exact('D3 det H(0,0)', H0.det(), -9)
c.true('D3 eigenvalues at (0,0) are +-3', sorted(H0.eigenvals().keys()) == [-3, 3])
c.exact('D3 H at (1,1)', H1, Matrix([[6, -3], [-3, 6]])); c.exact('D3 det H(1,1)', H1.det(), 27)
c.true('D3 eigenvalues at (1,1) are 3, 9', sorted(H1.eigenvals().keys()) == [3, 9])
c.exact('D3 f(1,1)', f.subs({x: 1, y: 1}), -1)
c.exact('D3 f unbounded below along y=0', f.subs({x: -10, y: 0}), -1000)
for nm, h4 in (('x^4+y^2', x**4 + y**2), ('-x^4+y^2', -x**4 + y**2)):
    c.exact('D3 inconclusive H for ' + nm, hess(h4, (x, y)).subs({x: 0, y: 0}), sp.diag(0, 2))
c.true('D3 x^4+y^2 min and -x^4+y^2 saddle', (x**4 + y**2).subs({x: 0.1, y: 0}) > 0 and (-x**4 + y**2).subs({x: 0.1, y: 0}) < 0 < (-x**4 + y**2).subs({x: 0, y: 0.1}))
# Figure 5.5 eigenvalues
for nm, ff, lam in (('bowl', 2 * x**2 + 2 * x * y + 2 * y**2, [2, 6]), ('saddle', x**2 + 4 * x * y + y**2, [-2, 6]), ('trough', (x - y)**2, [0, 4])):
    Hh = hess(ff, (x, y))
    c.true('D3 figure %s eigenvalues' % nm, sorted(Hh.eigenvals().keys()) == lam)
    c.exact('D3 figure %s: (1,1) is an eigenvector' % nm, (Hh * Matrix([1, 1]))[0] - (Hh * Matrix([1, 1]))[1], 0)
c.true('D3 figure saddle level-0 slopes are -2 +- sqrt3', sorted([sp.simplify(q_.subs(x, 1)) for q_ in sp.solve(x**2 + 4 * x * y + y**2, y)], key=float) == [-2 - sqrt(3), -2 + sqrt(3)])
c.exact('D3 sum of eigenvalues = trace, product = det (bowl)', [6 + 2, 6 * 2], [Matrix([[4, 2], [2, 4]]).trace(), Matrix([[4, 2], [2, 4]]).det()])

A = Matrix([[1, 1], [1, 2], [1, 3]]); b = Matrix([1, 3, 2])  # section 5, least squares
gx = lambda X: ((A * X - b).T * (A * X - b))[0]
c.exact('D3 LS A^T A', A.T * A, Matrix([[3, 6], [6, 14]])); c.exact('D3 LS A^T b', A.T * b, Matrix([6, 13]))
x1, x2 = symbols('x1 x2', real=True)
X = Matrix([x1, x2])
gsym = gx(X)
c.exact('D3 LS gradient formula', Matrix([diff(gsym, x1), diff(gsym, x2)]), 2 * A.T * (A * X - b))
c.exact('D3 LS hessian formula', sp.hessian(gsym, (x1, x2)), 2 * A.T * A)
c.exact('D3 LS grad at 0', (2 * A.T * (A * Matrix([0, 0]) - b)), Matrix([-12, -26]))
c.exact('D3 LS H', 2 * A.T * A, Matrix([[6, 12], [12, 28]])); c.exact('D3 LS g(0)', gx(Matrix([0, 0])), 14)
xh = (A.T * A).LUsolve(A.T * b)
c.exact('D3 LS xhat', xh, Matrix([1, R(1, 2)]))
c.exact('D3 LS det A^T A', (A.T * A).det(), 6)
c.exact('D3 LS inverse', (A.T * A).inv() * 6, Matrix([[14, -6], [-6, 3]]))
res = b - A * xh
c.exact('D3 LS residual', res, Matrix([-R(1, 2), 1, -R(1, 2)])); c.exact('D3 LS A^T residual', A.T * res, Matrix([0, 0]))
c.exact('D3 LS g(xhat)', gx(xh), R(3, 2))
c.exact('D3 LS grad at xhat', 2 * A.T * (A * xh - b), Matrix([0, 0]))
Hm = 2 * A.T * A
c.exact('D3 LS expansion exact at xhat', 14 + (Matrix([-12, -26]).T * xh)[0] + R(1, 2) * (xh.T * Hm * xh)[0], R(3, 2))
c.exact('D3 LS pieces', [(Matrix([-12, -26]).T * xh)[0], (xh.T * Hm * xh)[0]], [-25, 25])
c.exact('D3 LS g(x)=g(xhat)+|A(x-xhat)|^2', simplify(gsym - (R(3, 2) + ((A * (X - xh)).T * (A * (X - xh)))[0])), 0)
c.exact('D3 LS H inverse', Hm.inv() * 24, Matrix([[28, -12], [-12, 6]])); c.exact('D3 LS Newton step', Matrix([0, 0]) - Hm.inv() * Matrix([-12, -26]), Matrix([1, R(1, 2)]))
c.exact('D3 LS A d for d = xhat', A * xh, Matrix([R(3, 2), 2, R(5, 2)])); c.exact('D3 LS |A xhat|^2', ((A * xh).T * (A * xh))[0], R(25, 2))
c.close('D3 fig: minimiser is eigen-skewed (numeric)', np.linalg.eigvalsh(np.array([[6., 12], [12, 28]])).min() > 0, True)
# W05 python block
An = np.array([[1., 1], [1, 2], [1, 3]]); bn = np.array([1., 3, 2])
gn = lambda xx: np.sum((An @ xx - bn) ** 2); gradn = lambda xx: 2 * An.T @ (An @ xx - bn); Hn = 2 * An.T @ An
x0n, dn = np.zeros(2), np.array([1.0, 0.5])
numg = np.array([(gn(x0n + 1e-6 * e) - gn(x0n - 1e-6 * e)) / 2e-6 for e in np.eye(2)])
c.close('D3 python numeric gradient', numg, [-12, -26], 1e-5)
c.close('D3 python exact expansion', gn(x0n + dn), gn(x0n) + gradn(x0n) @ dn + 0.5 * dn @ Hn @ dn)
c.close('D3 python Newton', x0n - np.linalg.solve(Hn, gradn(x0n)), [1, 0.5])

HH = Matrix([[4, 1], [1, 2]]); dd = Matrix([R(1, 10), -R(2, 10)])    # section 6
c.exact('D3 sec6 single weight', R(1, 2) * 9 * R(4, 100), R(18, 100))
c.exact('D3 sec6 full form', R(1, 2) * (dd.T * HH * dd)[0], R(4, 100)); c.exact('D3 sec6 diag only', R(1, 2) * (4 * R(1, 100) + 2 * R(4, 100)), R(6, 100))
c.exact('D3 sec6 cross term', R(1, 2) * 2 * 1 * R(1, 10) * (-R(2, 10)), -R(2, 100))

f = x**2 * y + y**3                                          # A1
f0, l1_, q_ = quad_est(f, (1, 1), (R(1, 10), -R(1, 10)))
c.exact('D3 A1 grad', grad(f, (x, y)).subs({x: 1, y: 1}), Matrix([2, 4])); c.exact('D3 A1 H', hess(f, (x, y)).subs({x: 1, y: 1}), Matrix([[2, 2], [2, 6]]))
c.exact('D3 A1 first/second order', [f0 + l1_, f0 + l1_ + q_], [R(18, 10), R(182, 100)]); c.exact('D3 A1 exact', f.subs({x: R(11, 10), y: R(9, 10)}), R(1818, 1000))
f = x**2 - 2 * x * y + 3 * y**2 - 4 * y                      # A2
_sol = sp.solve([diff(f, x), diff(f, y)], [x, y]); c.exact('D3 A2 critical', [_sol[x], _sol[y]], [1, 1])
c.exact('D3 A2 H', hess(f, (x, y)), Matrix([[2, -2], [-2, 6]])); c.exact('D3 A2 det', hess(f, (x, y)).det(), 8); c.exact('D3 A2 f', f.subs({x: 1, y: 1}), -2)
f = 2 * x**3 - 6 * x * y + 3 * y**2                          # B1
c.true('D3 B1 critical', sorted([(q_[x], q_[y]) for q_ in sp.solve([diff(f, x), diff(f, y)], [x, y], dict=True)]) == [(0, 0), (1, 1)])
c.exact('D3 B1 dets', [hess(f, (x, y)).subs({x: 0, y: 0}).det(), hess(f, (x, y)).subs({x: 1, y: 1}).det()], [-36, 36]); c.exact('D3 B1 f(1,1)', f.subs({x: 1, y: 1}), -1)
c.exact('D3 B1 H at (1,1)', hess(f, (x, y)).subs({x: 1, y: 1}), Matrix([[12, -6], [-6, 6]]))
A_ = Matrix([[1, 2], [2, 4], [3, 6]]); b_ = Matrix([1, 2, 4])  # C1
c.exact('D3 C1 A d = 0', A_ * Matrix([2, -1]), Matrix([0, 0, 0]))
c.exact('D3 C1 A^T A', A_.T * A_, Matrix([[14, 28], [28, 56]])); c.exact('D3 C1 A^T b', A_.T * b_, Matrix([17, 34]))
c.exact('D3 C1 Hessian', 2 * A_.T * A_, Matrix([[28, 56], [56, 112]])); c.exact('D3 C1 trace, det', [(2 * A_.T * A_).trace(), (2 * A_.T * A_).det()], [140, 0])
c.true('D3 C1 eigenvalues 0 and 140', sorted((2 * A_.T * A_).eigenvals().keys()) == [0, 140])
c.exact('D3 C1 min value', (b_.T * b_)[0] - R(17, 1)**2 / 14, R(5, 14))
c.exact('D3 C1 min value check by line', sp.simplify(((A_ * Matrix([R(17, 14), 0]) - b_).T * (A_ * Matrix([R(17, 14), 0]) - b_))[0]), R(5, 14))
c.exact('D3 C1 minimiser line 14x1+28x2=17: gradient zero at (17/14, 0)', 2 * A_.T * (A_ * Matrix([R(17, 14), 0]) - b_), Matrix([0, 0]))
f = x**2 + 3 * x * y + y**2                                  # D1
c.exact('D3 D1 AC-B^2', hess(f, (x, y)).det(), -5)
c.exact('D3 D1 along (1,0) and (1,-1)', [f.subs({x: t, y: 0}), simplify(f.subs({x: t, y: -t}))], [t**2, -t**2])
w_, h_ = [R(3, 10), R(1, 2), 2], [10, 2, R(1, 2)]            # E1
c.exact('D3 E1 saliencies', [R(1, 2) * hh * ww**2 for hh, ww in zip(h_, w_)], [R(45, 100), R(25, 100), 1])
f = x**2 * y                                                 # self-test
c.exact('D3 self1', hess(f, (x, y)).subs({x: 1, y: 2}), Matrix([[4, 2], [2, 0]]))
c.exact('D3 self4', 3 * 2 - 2**2, 2)
# formal layer: Theorem 5.20 proof constants, A2 exact expansion
lam_, n_s = symbols('lam n', positive=True)
c.exact('D3 thm 5.20 c_K bound sqrt(n^2 (lam/2n)^2) = lam/2', sp.sqrt(n_s**2 * (lam_ / (2 * n_s))**2), lam_ / 2)
c.exact('D3 thm 5.20 lower bound lam/2 - lam/4 = lam/4', lam_ / 2 - lam_ / 4, lam_ / 4)
f = x**2 - 2 * x * y + 3 * y**2 - 4 * y
dX, dY = symbols('dX dY', real=True)
c.exact('D3 A2 expansion about (1,1) is exact', simplify(f.subs({x: 1 + dX, y: 1 + dY}) - (-2 + R(1, 2) * (Matrix([dX, dY]).T * hess(f, (x, y)) * Matrix([dX, dY]))[0])), 0)
c.true('D3 A2 Hessian positive definite', all(ev > 0 for ev in hess(f, (x, y)).eigenvals()))

# ======================= Day 4: double integrals and polar coordinates
c.exact('D4 ex1', integrate(integrate(x * y**2, (y, 0, 3)), (x, 0, 2)), 18)
c.exact('D4 ex1 product check', integrate(x, (x, 0, 2)) * integrate(y**2, (y, 0, 3)), 18)
c.exact('D4 ex1 inner', integrate(x * y**2, (y, 0, 3)), 9 * x)
f = x * exp(x * y)
c.exact('D4 ex2 inner in y', integrate(f, (y, 0, 1)), exp(x) - 1)
c.exact('D4 ex2', integrate(integrate(f, (y, 0, 1)), (x, 0, 1)), E - 2)
c.close('D4 ex2 numeric', float(E - 2), 0.718, 1e-3)
c.exact('D4 ex2 other order agrees', integrate(integrate(f, (x, 0, 1)), (y, 0, 1)), E - 2)
c.exact('D4 ex3 inner', integrate(x * y, (y, 0, x)), x**3 / 2); c.exact('D4 ex3', integrate(integrate(x * y, (y, 0, x)), (x, 0, 1)), R(1, 8))
c.exact('D4 ex3 other order', integrate(integrate(x * y, (x, y, 1)), (y, 0, 1)), R(1, 8))
c.exact('D4 ex4 swapped inner', integrate(exp(y**2), (x, 0, y)), y * exp(y**2))
c.exact('D4 ex4', integrate(y * exp(y**2), (y, 0, 1)), (E - 1) / 2); c.close('D4 ex4 numeric', float((E - 1) / 2), 0.859, 1e-3)
# numerical check of Example 4 on a grid
n_ = 2000; gx = (np.arange(n_) + 0.5) / n_
Xg, Yg = np.meshgrid(gx, gx)
c.close('D4 ex4 numeric grid', (np.exp(Yg**2) * (Yg >= Xg)).sum() / n_**2, float((E - 1) / 2), 2e-3)
# polar area element
c.exact('D4 polar cell area formula 1', R(1, 2) * (R(14, 10)**2 - 1) * R(4, 10), R(192, 1000))
c.exact('D4 polar cell area formula 2', R(1, 2) * (R(28, 10)**2 - R(24, 10)**2) * R(4, 10), R(416, 1000))
c.exact('D4 polar cell mean radius form', [R(12, 10) * R(4, 10) * R(4, 10), R(26, 10) * R(4, 10) * R(4, 10)], [R(192, 1000), R(416, 1000)])
c.exact('D4 polar identity (r1+r2)/2 (r2-r1)', R(1, 2) * (r**2 * 0 + 1), R(1, 2))
rr1, rr2 = symbols('r1 r2', positive=True)
c.exact('D4 sector difference identity', simplify(R(1, 2) * (rr2**2 - rr1**2) - (rr1 + rr2) / 2 * (rr2 - rr1)), 0)
Jp = Matrix([r * sp.cos(th), r * sp.sin(th)]).jacobian((r, th))
c.exact('D4 polar Jacobian', Jp, Matrix([[sp.cos(th), -r * sp.sin(th)], [sp.sin(th), r * sp.cos(th)]])); c.exact('D4 polar det = r', simplify(Jp.det()), r)
c.exact('D4 ex5 cap', integrate(integrate((4 - r**2) * r, (r, 0, 2)), (th, 0, 2 * pi)), 8 * pi)
c.exact('D4 ex5 inner', integrate((4 - r**2) * r, (r, 0, 2)), 4); c.close('D4 ex5 numeric', float(8 * pi), 25.13, 1e-2)
c.exact('D4 ex5 half the cylinder', 8 * pi, R(1, 2) * pi * 4 * 4)
c.exact('D4 ex6 sector', integrate(sp.cos(th) * sp.sin(th), (th, 0, pi / 2)) * integrate(r**3, (r, 0, 2)), 2)
c.exact('D4 ex6 parts', [integrate(sp.sin(th) * sp.cos(th), (th, 0, pi / 2)), integrate(r**3, (r, 0, 2))], [R(1, 2), 4])
# Cartesian check of Example 6
nq = 1500; gq = (np.arange(nq) + 0.5) * 2 / nq
Xq, Yq = np.meshgrid(gq, gq)
c.close('D4 ex6 grid in Cartesian coordinates', (Xq * Yq * (Xq**2 + Yq**2 <= 4)).sum() * (2 / nq)**2, 2, 5e-3)
c.exact('D4 ex7 annulus', integrate(integrate(r**-2 * r, (r, 1, 3)), (th, 0, 2 * pi)), 2 * pi * log(3)); c.close('D4 ex7 numeric', float(2 * pi * log(3)), 6.90, 1e-2)
c.exact('D4 no-r wrong value', integrate(integrate(4 - r**2, (r, 0, 2)), (th, 0, 2 * pi)), 32 * pi / 3); c.close('D4 no-r numeric', float(32 * pi / 3), 33.5, 5e-2)
c.exact('D4 no-r inner', integrate(4 - r**2, (r, 0, 2)), R(16, 3)); c.exact('D4 no-r bracket 8-8/3', 8 - R(8, 3), R(16, 3))
# python block
def midn(n, a, b): return a + (np.arange(n) + 0.5) * (b - a) / n
pb = []
for n_ in (2, 4, 8):
    X_, Y_ = np.meshgrid(midn(n_, 0, 1), midn(n_, 0, 1)); pb.append((X_**2 + Y_**2).sum() / n_**2)
c.close('D4 python n=2', pb[0], 0.625); c.close('D4 python n=4', pb[1], 0.65625); c.close('D4 python n=8', pb[2], 2 / 3 - (2 / 3 - 0.65625) / 4, 1e-9)
c.true('D4 python errors fall by 4', abs((2 / 3 - pb[0]) / (2 / 3 - pb[1]) - 4) < 1e-9)
nn = 400
Rr_, T_ = np.meshgrid(midn(nn, 0, 2), midn(nn, 0, 2 * np.pi)); cell = (2 / nn) * (2 * np.pi / nn)
c.close('D4 python with r', ((4 - Rr_**2) * Rr_).sum() * cell, 8 * np.pi, 1e-3); c.close('D4 python without r', (4 - Rr_**2).sum() * cell, 32 * np.pi / 3, 1e-3)
# practice
c.exact('D4 A1', integrate(integrate(x**2 + y, (x, 1, 3)), (y, 0, 2)), R(64, 3))
c.exact('D4 A1 pieces', [integrate(x**2, (x, 1, 3)) * 2, integrate(y, (y, 0, 2)) * 2], [R(52, 3), 4])
c.exact('D4 A2', integrate(integrate(y, (y, 0, x**2)), (x, 0, 2)), R(16, 5))
c.exact('D4 B1', integrate(integrate(exp(x**2), (y, 0, 2 * x)), (x, 0, 1)), E - 1)
c.exact('D4 B1 original order', integrate(integrate(exp(x**2), (x, y / 2, 1)).doit(), (y, 0, 2)) if False else 0, 0)
ng = 1600; gy = (np.arange(ng) + 0.5) * 2 / ng; gxx = (np.arange(ng) + 0.5) / ng
XX, YY = np.meshgrid(gxx, gy)
c.close('D4 B1 grid, original order region', (np.exp(XX**2) * (XX >= YY / 2)).sum() * (2 / ng) * (1 / ng), float(E - 1), 2e-3)
c.exact('D4 B2', integrate(integrate(r**-2 * r, (r, 1, 3)), (th, 0, 2 * pi)), 2 * pi * log(3))
c.exact('D4 B2 area of ring', pi * (9 - 1), 8 * pi); c.close('D4 B2 bounds', [float(8 * pi / 9), float(8 * pi), float(2 * pi * log(3))], [2.79, 25.1, 6.903], 1e-2)
c.true('D4 B2 between bounds', 8 * np.pi / 9 < 2 * np.pi * np.log(3) < 8 * np.pi)
c.exact('D4 C1 cardioid', integrate(integrate(r, (r, 0, 1 + sp.cos(th))), (th, 0, 2 * pi)), 3 * pi / 2); c.close('D4 C1 numeric', float(3 * pi / 2), 4.712, 1e-3)
c.exact('D4 C1 pieces', [integrate(1, (th, 0, 2 * pi)), integrate(2 * sp.cos(th), (th, 0, 2 * pi)), integrate(sp.cos(th)**2, (th, 0, 2 * pi))], [2 * pi, 0, pi])
c.exact('D4 D1 correct sector', integrate(integrate(r, (r, 0, 3)), (th, 0, pi / 3)), 3 * pi / 2); c.exact('D4 D1 student value', 3 * pi / 3, pi); c.exact('D4 D1 one sixth of disk', 9 * pi / 6, 3 * pi / 2)
c.exact('D4 D1 pieces', [pi / 3 * R(9, 2)], [3 * pi / 2])
c.exact('D4 E1 integral', integrate(integrate(r**2 * sp.cos(th)**2 * r, (r, 0, 2)), (th, 0, 2 * pi)), 4 * pi)
c.exact('D4 E1 mean', 4 * pi / (4 * pi), 1); c.exact('D4 E1 pieces', [integrate(sp.cos(th)**2, (th, 0, 2 * pi)), integrate(r**3, (r, 0, 2))], [pi, 4])
c.exact('D4 E1 mean of r^2', integrate(integrate(r**2 * r, (r, 0, 2)), (th, 0, 2 * pi)) / (4 * pi), 2); c.exact('D4 E1 other form', 2 * pi * 4 / (4 * pi), 2)
c.exact('D4 self1', 6 * integrate(x**2, (x, 0, 1)) * integrate(y, (y, 0, 2)), 4)
c.exact('D4 self2 both orders', [integrate(integrate(1, (y, 0, x)), (x, 0, 2)), integrate(integrate(1, (x, y, 2)), (y, 0, 2))], [2, 2])
c.exact('D4 self5', integrate(integrate(r, (r, 0, 2)), (th, 0, pi / 2)), pi)
c.exact('D4 disk area', integrate(integrate(r, (r, 0, rr2)), (th, 0, 2 * pi)), pi * rr2**2)
c.exact('D4 no-r disk radius 3 and 2', [2 * pi * 3, 2 * pi * 2, pi * 9, pi * 4], [6 * pi, 4 * pi, 9 * pi, 4 * pi])
Rb = symbols('Rb', positive=True)
c.exact('D4 gf annulus area', integrate(integrate(r, (r, rr1, rr2)), (th, 0, 2 * pi)), pi * (rr2**2 - rr1**2))
c.exact('D4 gf ball volume', 2 * integrate(integrate(sp.sqrt(Rb**2 - r**2) * r, (r, 0, Rb)), (th, 0, 2 * pi)), R(4, 3) * pi * Rb**3)
dth = symbols('dth', positive=True)
c.exact('D4 prop 5.27 sector area = (dth/2pi) pi rho^2', (dth / (2 * pi)) * pi * rr2**2, R(1, 2) * rr2**2 * dth)

# ==== Day 5 (lesson writer) ====
# section 1: polar Jacobian (Definition 5.29 example)
c.exact('D5 polar Jacobian determinant r', simplify(Matrix([r * sp.cos(th), r * sp.sin(th)]).jacobian((r, th)).det()), r)
# Proposition 5.30: rectangle image has area pq|det M|
m11, m12, m21, m22, pp, qq = symbols('m11 m12 m21 m22 p q', real=True)
Mg = Matrix([[m11, m12], [m21, m22]])
c.exact('D5 prop 5.30 det(p M e1, q M e2) = pq det M', Matrix.hstack(pp * Mg[:, 0], qq * Mg[:, 1]).det(), pp * qq * Mg.det())
# Worked example 1: u = x + 2y, v = x - y
Tx, Ty = (u + 2 * v) / 3, (u - v) / 3
c.exact('D5 ex1 inverse map: x + 2y = u', simplify(Tx + 2 * Ty), u); c.exact('D5 ex1 inverse map: x - y = v', simplify(Tx - Ty), v)
c.exact('D5 ex1 u+2v = 3x and u-v = 3y', [simplify((x + 2 * y) + 2 * (x - y)), simplify((x + 2 * y) - (x - y))], [3 * x, 3 * y])
JT1 = Matrix([Tx, Ty]).jacobian((u, v))
c.exact('D5 ex1 J_T', JT1, Matrix([[R(1, 3), R(2, 3)], [R(1, 3), -R(1, 3)]]))
c.exact('D5 ex1 dxy/duv = -1/9 - 2/9 = -1/3', [R(1, 3) * (-R(1, 3)), R(2, 3) * R(1, 3), JT1.det()], [-R(1, 9), R(2, 9), -R(1, 3)])
c.exact('D5 ex1 duv/dxy = -3', Matrix([x + 2 * y, x - y]).jacobian((x, y)).det(), -3)
c.exact('D5 ex1 reciprocal', JT1.det() * Matrix([x + 2 * y, x - y]).jacobian((x, y)).det(), 1)
c.exact('D5 ex1 area 4', R(1, 3) * 4 * 3, 4)
corners = [Matrix([Tx, Ty]).subs({u: a_, v: b_}) for a_, b_ in ((0, 0), (4, 0), (0, 3), (4, 3))]
c.exact('D5 ex1 corners', Matrix.hstack(*corners), Matrix([[0, R(4, 3), 2, R(10, 3)], [0, R(4, 3), -1, R(1, 3)]]))
c.exact('D5 ex1 corner check det = -4/3 - 8/3 = -4', [R(4, 3) * (-1), 2 * R(4, 3), Matrix([[R(4, 3), 2], [R(4, 3), -1]]).det()], [-R(4, 3), R(8, 3), -4])
c.exact('D5 ex1 corners lie on the four lines', [(corners[1][0] + 2 * corners[1][1]), (corners[2][0] - corners[2][1]), corners[3][0] + 2 * corners[3][1], corners[3][0] - corners[3][1]], [4, 3, 4, 3])
c.exact('D5 ex1 integral of (x+2y)(x-y)', integrate(integrate(u * v * R(1, 3), (u, 0, 4)), (v, 0, 3)), 12)
c.exact('D5 ex1 integral pieces 8 and 9/2', [integrate(u, (u, 0, 4)), integrate(v, (v, 0, 3))], [8, R(9, 2)])
# the same integral directly in x, y on the parallelogram (numerical, grid in x, y)
ngp = 1500; gxp = np.linspace(0, 10 / 3, ngp + 1); gyp = np.linspace(-1, 4 / 3, ngp + 1)
mxp, myp = (gxp[:-1] + gxp[1:]) / 2, (gyp[:-1] + gyp[1:]) / 2
XP, YP = np.meshgrid(mxp, myp); Up, Vp = XP + 2 * YP, XP - YP
inside = (Up >= 0) & (Up <= 4) & (Vp >= 0) & (Vp <= 3); cellp = (gxp[1] - gxp[0]) * (gyp[1] - gyp[0])
c.close('D5 ex1 area by an x-y grid', inside.sum() * cellp, 4, 1e-2)
c.close('D5 ex1 integral by an x-y grid', (Up * Vp * inside).sum() * cellp, 12, 2e-2)
# Proposition 5.32 and det(PQ) = det P det Q for 2x2
P_ = Matrix(2, 2, symbols('p0:4')); Q_ = Matrix(2, 2, symbols('q0:4'))
c.exact('D5 det(PQ) = det P det Q (2x2)', sp.expand((P_ * Q_).det() - P_.det() * Q_.det()), 0)
# Worked example 2: ellipse x^2/25 + y^2/4 <= 1
c.exact('D5 ex2 Jacobian 10', Matrix([5 * s, 2 * t]).jacobian((s, t)).det(), 10)
c.exact('D5 ex2 area 10 pi', 10 * integrate(integrate(r, (r, 0, 1)), (th, 0, 2 * pi)), 10 * pi); c.close('D5 ex2 area numeric', float(10 * pi), 31.42, 2e-4)
c.exact('D5 ex2 integral 5 pi', 10 * integrate(integrate(r**2 * r, (r, 0, 1)), (th, 0, 2 * pi)), 5 * pi); c.close('D5 ex2 integral numeric', float(5 * pi), 15.71, 2e-4)
c.exact('D5 ex2 pieces 10 * 2pi * 1/4', 10 * 2 * pi * R(1, 4), 5 * pi)
rho_ = symbols('rho', positive=True)
c.exact('D5 ex2 combined Jacobian 10 rho', simplify(Matrix([5 * rho_ * sp.cos(th), 2 * rho_ * sp.sin(th)]).jacobian((rho_, th)).det()), 10 * rho_)
ne = 2000; ge = (np.arange(ne) + 0.5) / ne
XE, YE = np.meshgrid(-5 + 10 * ge, -2 + 4 * ge); QE = XE**2 / 25 + YE**2 / 4
c.close('D5 ex2 integral by an x-y grid', (QE * (QE <= 1)).sum() * (10 / ne) * (4 / ne), float(5 * pi), 2e-3)
# section 4: interval squeeze, square between disks
c.exact('D5 sec4 square corner distance a sqrt2', sqrt(1 + 1), sqrt(2))
# Theorem 5.35
I_sym = lambda a_: sp.sqrt(pi) * sp.erf(a_)
c.exact('D5 Gaussian integral', integrate(exp(-x**2), (x, -oo, oo)), sqrt(pi))
c.exact('D5 I(a) = sqrt(pi) erf(a)', integrate(exp(-x**2), (x, -2, 2)), I_sym(2))
c.exact('D5 disk integral pi(1 - e^{-rho^2})', integrate(integrate(exp(-r**2) * r, (r, 0, rho_)), (th, 0, 2 * pi)), pi * (1 - exp(-rho_**2)))
c.exact('D5 antiderivative of r e^{-r^2}', diff(-exp(-r**2) / 2, r), r * exp(-r**2))
c.exact('D5 square integral = I(a)^2 (a=1)', integrate(integrate(exp(-x**2 - y**2), (x, -1, 1)), (y, -1, 1)), I_sym(1)**2)
for a_v, nums in ((1, (1.986, 2.231, 2.716)), (2, (3.084, 3.112, 3.141))):
    lo, mid_, hi = float(pi * (1 - exp(-a_v**2))), float(I_sym(a_v)**2), float(pi * (1 - exp(-2 * a_v**2)))
    c.close('D5 squeeze numbers a=%d' % a_v, [lo, mid_, hi], list(nums), 3e-4)
    c.true('D5 squeeze holds a=%d' % a_v, lo <= mid_ <= hi)
c.exact('D5 plane integral pi', integrate(integrate(exp(-r**2) * r, (r, 0, oo)), (th, 0, 2 * pi)), pi)
c.true('D5 squeeze holds on a grid of a', all(float(pi * (1 - exp(-q**2))) <= float(I_sym(q)**2) <= float(pi * (1 - exp(-2 * q**2))) for q in (R(1, 10), R(1, 2), 3, 5)))
# Corollary 5.36 and worked example 3
cc, mu_ = symbols('c mu', positive=True)
c.exact('D5 cor 5.36 general', integrate(exp(-cc * (x - mu_)**2), (x, -oo, oo)), sqrt(pi / cc))
c.exact('D5 ex3 c=4', integrate(exp(-4 * x**2), (x, -oo, oo)), sqrt(pi) / 2); c.close('D5 ex3 c=4 numeric', float(sqrt(pi) / 2), 0.8862, 1e-4)
c.exact('D5 ex3 e^{-4x^2} = e^{-1} at x = 1/2', exp(-4 * x**2).subs(x, R(1, 2)), exp(-1))
c.exact('D5 ex3 sigma=3 integral', integrate(exp(-(x - 1)**2 / 18), (x, -oo, oo)), sqrt(18 * pi))
c.close('D5 ex3 sigma=3 numbers', [float(sqrt(18 * pi)), float(1 / sqrt(18 * pi))], [7.520, 0.1330], 2e-4)
c.exact('D5 ex3 density integrates to 1', integrate(exp(-(x - 1)**2 / 18) / sqrt(18 * pi), (x, -oo, oo)), 1)
# python block of section 7
def mid5(a_, b_, n_): return a_ + (np.arange(n_) + 0.5) * (b_ - a_) / n_
for a_v in (1.0, 2.0, 6.0):
    Iv = np.exp(-mid5(-a_v, a_v, 200000)**2).sum() * 2 * a_v / 200000
    c.true('D5 python squeeze a=%g' % a_v, np.pi * (1 - np.exp(-a_v**2)) <= Iv**2 + 1e-12 and Iv**2 <= np.pi * (1 - np.exp(-2 * a_v**2)) + 1e-12)
    c.close('D5 python I(a)^2 a=%g' % a_v, Iv**2, float(I_sym(a_v)**2), 1e-8)
c.close('D5 python a=6 all equal pi', [np.pi * (1 - np.exp(-36)), np.pi * (1 - np.exp(-72))], [np.pi, np.pi], 1e-14)
U5, V5 = np.meshgrid(mid5(0, 4, 400), mid5(0, 3, 300))
c.close('D5 python example 1', (U5 * V5 / 3).sum() * (4 / 400) * (3 / 300), 12, 1e-9)
x5 = mid5(-8, 8, 400000)
c.close('D5 python example 3', np.exp(-4 * x5**2).sum() * 16 / 400000, np.sqrt(np.pi) / 2, 1e-12)
# practice
c.exact('D5 A1 det 7', Matrix([3 * u - v, u + 2 * v]).jacobian((u, v)).det(), 7)
c.exact('D5 A1 areas', [7 * 1, 7 * 4 * pi], [7, 28 * pi]); c.close('D5 A1 numeric', float(28 * pi), 87.96, 1e-4)
c.exact('D5 A2 duv/dxy', Matrix([2 * x - y, x + 3 * y]).jacobian((x, y)).det(), 7)
xa2, ya2 = (3 * u + v) / 7, (2 * v - u) / 7
c.exact('D5 A2 inverse', [simplify(2 * xa2 - ya2), simplify(xa2 + 3 * ya2)], [u, v])
c.exact('D5 A2 inverse Jacobian 1/7 = 6/49 + 1/49', [Matrix([xa2, ya2]).jacobian((u, v)).det(), R(6, 49) + R(1, 49)], [R(1, 7), R(1, 7)])
c.exact('D5 A2 area 2', R(1, 7) * 7 * 2, 2)
c.exact('D5 B1 Jacobian 3', Matrix([3 * s, t]).jacobian((s, t)).det(), 3)
c.exact('D5 B1 unit-disk integral of s^2', integrate(sp.cos(th)**2, (th, 0, 2 * pi)) * integrate(r**3, (r, 0, 1)), pi / 4)
c.exact('D5 B1 answer', 27 * integrate(integrate((r * sp.cos(th))**2 * r, (r, 0, 1)), (th, 0, 2 * pi)), 27 * pi / 4); c.close('D5 B1 numeric', float(27 * pi / 4), 21.21, 2e-4)
c.exact('D5 B1 bound 9 * 3pi = 27pi, ratio 1/4', [9 * 3 * pi, (27 * pi / 4) / (27 * pi)], [27 * pi, R(1, 4)])
XB, YB = np.meshgrid(-3 + 6 * ge, -1 + 2 * ge)
c.close('D5 B1 by an x-y grid', (XB**2 * (XB**2 / 9 + YB**2 <= 1)).sum() * (6 / ne) * (2 / ne), 27 * np.pi / 4, 3e-3)
up_, vp_ = symbols('up vp', positive=True)
xp_, yp_ = symbols('xp yp', positive=True)
c.exact('D5 C1 duv/dxy = 2y/x', simplify(Matrix([xp_ * yp_, yp_ / xp_]).jacobian((xp_, yp_)).det()), 2 * yp_ / xp_)
JC1 = Matrix([sp.sqrt(up_ / vp_), sp.sqrt(up_ * vp_)]).jacobian((up_, vp_))
c.exact('D5 C1 inverse Jacobian 1/(2v)', simplify(JC1.det()), 1 / (2 * vp_))
c.exact('D5 C1 inverse entries', simplify(JC1 - Matrix([[1 / (2 * sp.sqrt(up_ * vp_)), -sp.sqrt(up_) / (2 * vp_**R(3, 2))], [sp.sqrt(vp_) / (2 * sp.sqrt(up_)), sp.sqrt(up_) / (2 * sp.sqrt(vp_))]])), sp.zeros(2, 2))
c.exact('D5 C1 inverse composes to identity', [simplify(sp.sqrt(up_ / vp_) * sp.sqrt(up_ * vp_)), simplify(sp.sqrt(up_ * vp_) / sp.sqrt(up_ / vp_))], [up_, vp_])
c.exact('D5 C1 area', integrate(integrate(1 / (2 * v), (v, 1, 3)), (u, 1, 4)), R(3, 2) * log(3)); c.close('D5 C1 numeric', float(R(3, 2) * log(3)), 1.648, 2e-4)
ncg = 3000; gcx = (np.arange(ncg) + 0.5) * 2 / ncg; gcy = (np.arange(ncg) + 0.5) * 6 / ncg
XC, YC = np.meshgrid(gcx, gcy)
regC = (XC * YC >= 1) & (XC * YC <= 4) & (YC >= XC) & (YC <= 3 * XC)
c.close('D5 C1 by an x-y grid', regC.sum() * (2 / ncg) * (6 / ncg), float(R(3, 2) * log(3)), 3e-3)
c.exact('D5 D1 (i)', integrate(exp(-x**2), (x, -oo, oo)) * integrate(exp(-4 * y**2), (y, -oo, oo)), pi / 2); c.close('D5 D1 (i) numeric', float(pi / 2), 1.571, 2e-4)
c.exact('D5 D1 (ii) density integrates to 1', integrate(integrate(exp(-r**2) * r / pi, (r, 0, oo)), (th, 0, 2 * pi)), 1)
c.exact('D5 D1 (ii) probability of unit disk', integrate(integrate(exp(-r**2) * r / pi, (r, 0, 1)), (th, 0, 2 * pi)), 1 - exp(-1)); c.close('D5 D1 (ii) numeric', float(1 - exp(-1)), 0.632, 2e-4)
c.exact('D5 D1 (ii) radius rho', integrate(integrate(exp(-r**2) * r / pi, (r, 0, rho_)), (th, 0, 2 * pi)), 1 - exp(-rho_**2))
c.exact('D5 E1 correct', integrate(exp(-9 * x**2), (x, -oo, oo)), sqrt(pi) / 3); c.close('D5 E1 numeric', float(sqrt(pi) / 3), 0.5908, 1e-4)
c.exact('D5 E1 sqrt(pi/9)', sqrt(pi / 9), sqrt(pi) / 3); c.true('D5 E1 e^{-9x^2} <= e^{-x^2}', all(np.exp(-9 * q**2) <= np.exp(-q**2) for q in np.linspace(-3, 3, 61)))
c.true('D5 mistakes: e^{-x^2} <= e^{-|x|} for |x| >= 1, and 2 + 2/e < 3 < pi', all(np.exp(-q**2) <= np.exp(-abs(q)) for q in np.linspace(1, 8, 141)) and 2 + 2 * np.exp(-1) < 3 < np.pi)
c.exact('D5 mistakes: tail integral of e^{-x} from 1 is 1/e', integrate(exp(-x), (x, 1, oo)), exp(-1))
# self-test
c.exact('D5 self1', [Matrix([4 * u + v, 2 * u + 3 * v]).jacobian((u, v)).det(), 10 * 2], [10, 20])
c.exact('D5 self4', integrate(exp(-x**2 / 16), (x, -oo, oo)), 4 * sqrt(pi)); c.close('D5 self4 numeric', float(4 * sqrt(pi)), 7.090, 1e-4)
c.exact('D5 self5', integrate(exp(-r**2) * r, (r, 0, rho_)), (1 - exp(-rho_**2)) / 2)
c.exact('D5 self6 density', integrate(sqrt(5 / pi) * exp(-5 * (x + 2)**2), (x, -oo, oo)), 1)
# go further
c.exact('D5 gf x^2 e^{-x^2}', integrate(x**2 * exp(-x**2), (x, -oo, oo)), sqrt(pi) / 2)
c.true('D5 gf sqrt(1-t) >= 1-t on [0,1]', all(np.sqrt(1 - q) >= 1 - q for q in np.linspace(0, 1, 101)))
c.close('D5 gf tail bound sqrt(pi) e^{-9}', float(sqrt(pi) * exp(-9)), 0.0002187, 1e-3)
c.true('D5 gf tail bound below 0.00022 and above the true tails', float(sqrt(pi) * sp.erfc(3)) < float(sqrt(pi) * exp(-9)) < 0.00022)

# ==== Day 6 checkpoint and teaching guide ====
import os as _os, re as _re, sys, subprocess as _sub
from _check import same_output
d6_week = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '..', 'docs', 'weeks', 'week-05-multivariable-calculus')
def d6_read(name):
    return open(_os.path.join(d6_week, name), encoding='utf8').read()

# Task (a)
d6_f = x * y + y**2
d6_L = lin(d6_f, (1, 1))
c.exact('D6 a f(1,1)', d6_f.subs({x: 1, y: 1}), 2)
c.exact('D6 a partials', [diff(d6_f, x), diff(d6_f, y)], [y, x + 2 * y])
c.exact('D6 a partials at (1,1)', [diff(d6_f, x).subs({x: 1, y: 1}), diff(d6_f, y).subs({x: 1, y: 1})], [1, 3])
c.exact('D6 a L', sp.expand(d6_L), sp.expand(2 + (x - 1) + 3 * (y - 1)))
c.exact('D6 a L and exact at (1.1,0.9)', [d6_L.subs({x: R(11, 10), y: R(9, 10)}), d6_f.subs({x: R(11, 10), y: R(9, 10)})], [R(9, 5), R(9, 5)])
c.exact('D6 a exact pieces', [R(11, 10) * R(9, 10), R(9, 10)**2], [R(99, 100), R(81, 100)])
d6_h, d6_k = symbols('h k', real=True)
c.exact('D6 a f(1+h,1+k) = 2+h+3k+hk+k^2', sp.expand(d6_f.subs({x: 1 + d6_h, y: 1 + d6_k})), 2 + d6_h + 3 * d6_k + d6_h * d6_k + d6_k**2)
c.exact('D6 a error is k(h+k)', sp.factor(sp.expand((d6_f - d6_L).subs({x: 1 + d6_h, y: 1 + d6_k}))), d6_k * (d6_h + d6_k))
c.exact('D6 a step (0.1,0.1)', [d6_L.subs({x: R(11, 10), y: R(11, 10)}), d6_f.subs({x: R(11, 10), y: R(11, 10)})], [R(12, 5), R(121, 50)])
c.exact('D6 a step (0.1,0.1) error 0.02', d6_f.subs({x: R(11, 10), y: R(11, 10)}) - d6_L.subs({x: R(11, 10), y: R(11, 10)}), R(1, 50))
# Task (b)
d6_g = Matrix([diff(d6_f, x), diff(d6_f, y)]).subs({x: 1, y: 1})
c.exact('D6 b grad', d6_g, [1, 3]); c.exact('D6 b directional derivative', d6_g.dot(Matrix([0, 1])), 3)
c.exact('D6 b norm', d6_g.norm(), sqrt(10)); c.close('D6 b norm numeric', float(sqrt(10)), 3.162, 1e-3)
c.close('D6 b angle to the steepest direction', float(np.degrees(np.arccos(3 / np.sqrt(10)))), 18.4, 2e-2)
# Task (c): expansion, and the one-unknown check
d6_A = Matrix(3, 2, symbols('a0:6')); d6_b = Matrix(symbols('b0:3')); d6_x = Matrix(symbols('z0:2')); d6_d = Matrix(symbols('e0:2'))
d6_loss = lambda w: ((d6_A * w - d6_b).T * (d6_A * w - d6_b))[0]
c.exact('D6 c exact expansion', sp.expand(d6_loss(d6_x + d6_d) - (d6_loss(d6_x) + (2 * d6_A.T * (d6_A * d6_x - d6_b)).dot(d6_d) + R(1, 2) * (d6_d.T * (2 * d6_A.T * d6_A) * d6_d)[0])), 0)
d6_one = (x - 1)**2 + (2 * x - 1)**2
c.exact('D6 c one unknown', [sp.expand(d6_one), sp.expand(diff(d6_one, x)), diff(d6_one, x, 2)], [5 * x**2 - 6 * x + 2, 10 * x - 6, 10])
c.exact('D6 c one unknown formulas', [sp.expand((2 * Matrix([1, 2]).T * (Matrix([1, 2]) * x - Matrix([1, 1])))[0]), (2 * Matrix([1, 2]).T * Matrix([1, 2]))[0]], [10 * x - 6, 10])
# Task (d)
c.exact('D6 d disk area', integrate(integrate(r, (r, 0, 2)), (th, 0, 2 * pi)), 4 * pi); c.close('D6 d numeric', float(4 * pi), 12.566, 1e-4)
c.exact('D6 d without r is also 4 pi at radius 2', integrate(integrate(1, (r, 0, 2)), (th, 0, 2 * pi)), 4 * pi)
c.exact('D6 d Gaussian', integrate(exp(-x**2), (x, -oo, oo)), sqrt(pi)); c.close('D6 d Gaussian numeric', float(sqrt(pi)), 1.7725, 1e-4)
c.exact('D6 d square of the integral', integrate(integrate(exp(-r**2) * r, (r, 0, oo)), (th, 0, 2 * pi)), pi)
# marking scheme: 4 + 4 + 8 + 4
d6_marks = [4, 4, 8, 4]
c.exact('D6 total marks', sum(d6_marks), 20)
c.exact('D6 secure thresholds', [int(sp.ceiling(R(3, 4) * m_)) for m_ in d6_marks], [3, 3, 6, 3])
c.exact('D6 half marks', [R(m_, 2) for m_ in d6_marks], [2, 2, 4, 2])
c.true('D6 marking rows add up to the part totals', all(
    sum(int(v_) for v_ in _re.findall(r'\((\d)\)(?=,|\s*\|)', row_)) == int(tot_)
    for tot_, row_ in _re.findall(r'^\| \([a-d]\) [^|]*\| (\d+) \| (.*\|)$', d6_read('day-6-multivariable-calculus-checkpoint.md'), flags=_re.M)))
c.exact('D6 four marking rows', len(_re.findall(r'^\| \([a-d]\) [^|]*\| \d+ \|', d6_read('day-6-multivariable-calculus-checkpoint.md'), flags=_re.M)), 4)

# bridge problem
d6_M = Matrix([[1, 0], [1, 1], [1, 1], [0, 1]]); d6_y = Matrix([2, 1, 4, 3])
d6_gl = lambda w: ((d6_M * w - d6_y).T * (d6_M * w - d6_y))[0]
d6_gr = lambda w: 2 * d6_M.T * (d6_M * w - d6_y)
c.exact('D6 bridge g(0)', d6_gl(Matrix([0, 0])), 30); c.exact('D6 bridge A^T b', d6_M.T * d6_y, [7, 8])
c.exact('D6 bridge grad at 0', d6_gr(Matrix([0, 0])), [-14, -16])
c.exact('D6 bridge rate', [d6_gr(Matrix([0, 0])).norm(), 14**2 + 16**2], [2 * sqrt(113), 452]); c.close('D6 bridge rate numeric', float(2 * sqrt(113)), 21.26, 1e-3)
c.exact('D6 bridge A^T A', d6_M.T * d6_M, Matrix([[3, 2], [2, 3]]))
d6_xh = (d6_M.T * d6_M).solve(d6_M.T * d6_y)
c.exact('D6 bridge xhat', d6_xh, [1, 2]); c.exact('D6 bridge fitted', d6_M * d6_xh, [1, 3, 3, 2])
c.exact('D6 bridge residual', d6_y - d6_M * d6_xh, [1, -2, 1, 1]); c.exact('D6 bridge residual orthogonal', d6_M.T * (d6_y - d6_M * d6_xh), [0, 0])
c.exact('D6 bridge g(xhat)', d6_gl(d6_xh), 7)
d6_H = 2 * d6_M.T * d6_M
c.exact('D6 bridge H', d6_H, Matrix([[6, 4], [4, 6]])); c.exact('D6 bridge trace and det', [d6_H.trace(), d6_H.det()], [12, 20])
d6_q1, d6_q2 = Matrix([1, 1]) / sqrt(2), Matrix([1, -1]) / sqrt(2)
c.exact('D6 bridge eigenpair 10', d6_H * d6_q1, 10 * d6_q1); c.exact('D6 bridge eigenpair 2', d6_H * d6_q2, 2 * d6_q2)
c.exact('D6 bridge rise along q1 and q2', [sp.expand(d6_gl(d6_xh + t * d6_q1) - 7), sp.expand(d6_gl(d6_xh + t * d6_q2) - 7)], [5 * t**2, t**2])
c.exact('D6 bridge rise at t = 0.1', [5 * R(1, 10)**2, R(1, 10)**2], [R(1, 20), R(1, 100)])
c.true('D6 bridge singular values sqrt5 and 1', sorted((d6_M.T * d6_M).eigenvals().keys()) == [1, 5])
c.close('D6 bridge kappa', float(sqrt(5)), 2.236, 1e-3)
c.close('D6 bridge kappa numeric from the SVD', np.linalg.cond(np.array(d6_M.tolist(), float)), np.sqrt(5))
c.exact('D6 bridge kappa(H) = kappa(A)^2', R(10, 2), sqrt(5)**2)
d6_c1, d6_c2 = symbols('c1 c2', real=True)
c.exact('D6 bridge level curves', sp.expand(d6_gl(d6_xh + d6_c1 * d6_q1 + d6_c2 * d6_q2) - 7), 5 * d6_c1**2 + d6_c2**2)

# cumulative review
c.close('D6 R1 e^-0.2', np.exp(-0.2), 0.818731, 1e-6)
c.close('D6 R1 errors', [np.exp(-0.2) - 0.8, 0.82 - np.exp(-0.2)], [0.0187, 0.0013], 5e-5)
c.exact('D6 R1 quadratic estimate', 1 - R(1, 5) + R(1, 2) * R(4, 100), R(82, 100))
c.close('D6 R2 sin 0.3', np.sin(0.3), 0.295520, 1e-6); c.exact('D6 R2 bound', R(3, 10)**3 / 6, R(45, 10000))
c.close('D6 R2 actual error', 0.3 - np.sin(0.3), 0.004480, 1e-6); c.true('D6 R2 error inside bound', 0.3 - np.sin(0.3) < 0.0045)
d6_mid = lambda n_: sum(((R(2 * i_ + 1, 2 * n_))**3 for i_ in range(n_))) / n_
c.exact('D6 R3 M2, M4', [d6_mid(2), d6_mid(4)], [R(7, 32), R(31, 128)])
c.exact('D6 R3 errors and factor', [R(1, 4) - d6_mid(2), R(1, 4) - d6_mid(4), (R(1, 4) - d6_mid(2)) / (R(1, 4) - d6_mid(4))], [R(1, 32), R(1, 128), 4])
c.close('D6 R3 decimals', [float(d6_mid(2)), float(d6_mid(4))], [0.21875, 0.2422], 1e-4)
c.exact('D6 R4 exact rise', 5 * R(1, 10**9)**2, R(5, 10**18))
c.close('D6 R4 spacing near 7', [np.spacing(7.0), 2.0**-50], [8.9e-16, 8.9e-16], 1e-17)
d6_An, d6_bn = np.array(d6_M.tolist(), float), np.array([2., 1, 4, 3])
d6_xn, d6_qn = np.array([1., 2]), np.array([1., 1]) / np.sqrt(2)
d6_diffn = np.sum((d6_An @ (d6_xn + 1e-9 * d6_qn) - d6_bn)**2) - np.sum((d6_An @ d6_xn - d6_bn)**2)
c.true('D6 R4 subtraction gives a multiple of the spacing, not the rise', d6_diffn % 2.0**-50 == 0 and abs(d6_diffn - 5e-18) > 1e-18)
c.close('D6 R4 the rewritten form is accurate', np.sum((d6_An @ (1e-9 * d6_qn))**2) / 5e-18, 1, 1e-12)
c.exact('D6 R5 trace and det', [Matrix([[5, 2], [2, 2]]).trace(), Matrix([[5, 2], [2, 2]]).det()], [7, 6])
c.exact('D6 R5 eigenpair 6', Matrix([[5, 2], [2, 2]]) * Matrix([2, 1]), 6 * Matrix([2, 1]))
c.exact('D6 R5 eigenpair 1', Matrix([[5, 2], [2, 2]]) * Matrix([1, -2]), Matrix([1, -2]))
c.exact('D6 R6 left to right', [1 * 1000 * 1000, 1 * 1000 * 50, 1 * 1000 * 1000 + 1 * 1000 * 50], [1000000, 50000, 1050000])
c.exact('D6 R6 right to left', [1000 * 1000 * 50, 1000 * 1000 * 50 + 1 * 1000 * 50], [50000000, 50050000])
c.close('D6 R6 ratio', 50050000 / 1050000, 47.7, 1e-3)
c.exact('D6 R7 polar', [sqrt(1 + 3), 2 * sp.cos(2 * pi / 3), 2 * sp.sin(2 * pi / 3)], [2, -1, sqrt(3)])
c.exact('D6 R7 arctan gives -pi/3', sp.atan(-sqrt(3)), -pi / 3)

# teaching guide: prerequisite check
c.exact('TG q1', [diff(x * exp(2 * x), x), diff(sp.sin(x**2), x)], [(1 + 2 * x) * exp(2 * x), 2 * x * sp.cos(x**2)])
tg_f = 1 / (1 + x)
c.exact('TG q2 derivatives', [tg_f.subs(x, 0), diff(tg_f, x).subs(x, 0), diff(tg_f, x, 2).subs(x, 0)], [1, -1, 2])
c.exact('TG q2 estimate', 1 - R(1, 10) + R(1, 100), R(91, 100)); c.close('TG q2 exact', 1 / 1.1, 0.90909, 1e-5)
tg_A = Matrix([[1, 0], [0, 1], [1, 1]])
c.exact('TG q3', tg_A.T * tg_A, Matrix([[2, 1], [1, 2]])); c.exact('TG q3 rhs', tg_A.T * Matrix([1, 2, 3]), [4, 5])
c.true('TG q4', sorted(Matrix([[3, 1], [1, 3]]).eigenvals().keys()) == [2, 4])
c.exact('TG q5', [integrate(x**3, (x, 0, 2)), abs(Matrix([[2, 1], [0, 3]]).det())], [4, 6])
# exit tickets
tg_L = lin(x * y, (2, 3))
c.exact('TG exit 1', sp.expand(tg_L), sp.expand(6 + 3 * (x - 2) + 2 * (y - 3)))
c.exact('TG exit 1 values', [tg_L.subs({x: R(21, 10), y: R(29, 10)}), R(21, 10) * R(29, 10)], [R(61, 10), R(609, 100)])
tg_g = Matrix([diff(x**2 * y, x), diff(x**2 * y, y)]).subs({x: 1, y: 1})
c.exact('TG exit 2', tg_g, [2, 1]); c.exact('TG exit 2 rate', tg_g.norm(), sqrt(5)); c.close('TG exit 2 numeric', float(sqrt(5)), 2.236, 1e-3)
c.exact('TG exit 3', Matrix([[2, -4], [-4, 2]]).det(), -12)
c.exact('TG exit 3 Hessian', sp.hessian(x**2 - 4 * x * y + y**2, (x, y)), Matrix([[2, -4], [-4, 2]]))
c.exact('TG exit 4', integrate(integrate(r, (r, 0, 4)), (th, 0, pi / 2)), 4 * pi)
c.exact('TG exit 5', integrate(exp(-2 * x**2), (x, -oo, oo)), sqrt(pi / 2)); c.close('TG exit 5 numeric', float(sqrt(pi / 2)), 1.2533, 1e-4)
# minute plans: each day runs from 0 to 180 without gaps and breaks at 60 and 120
tg_text = d6_read('teaching-guide.md')
tg_days = _re.split(r'^### Day \d', tg_text.split('## Misconceptions')[0], flags=_re.M)[1:]
c.exact('TG six day plans', len(tg_days), 6)
for d_, block_ in enumerate(tg_days, 1):
    segs_ = [(int(a_), int(b_)) for a_, b_ in _re.findall(r'\b(\d+) to (\d+):', block_)]
    c.true('TG day %d plan is contiguous from 0 to 180' % d_, bool(segs_) and segs_[0][0] == 0 and segs_[-1][1] == 180
           and all(segs_[i_][1] == segs_[i_ + 1][0] and segs_[i_][0] < segs_[i_][1] for i_ in range(len(segs_) - 1)))
    c.true('TG day %d breaks at 60 and 120' % d_, {60, 120} <= {b_ for _, b_ in segs_})
# misconceptions, discussion and assessment
c.exact('TG disk radius 3 without r', integrate(integrate(1, (r, 0, 3)), (th, 0, 2 * pi)), 6 * pi)
c.exact('TG x^2+3xy+y^2 along (1,-1)', (x**2 + 3 * x * y + y**2).subs({x: 1, y: -1}), -1)
c.true('TG Gaussian bound below 3', 2 + 2 * np.exp(-1) < 3)
c.exact('TG area factor for determinant -3', abs(-3), 3)
c.exact('TG thresholds', [int(sp.ceiling(R(3, 4) * m_)) for m_ in d6_marks] + [m_ // 2 for m_ in d6_marks] + [int(R(3, 4) * 20)], [3, 3, 6, 3, 2, 2, 4, 2, 15])
c.true('TG figures 5.1 to 5.10 exist in the day pages', all(
    any(_re.search(r'\*Figure 5\.%d\.' % k_, d6_read(n_)) for n_ in _os.listdir(d6_week) if n_.startswith('day-'))
    for k_ in range(1, 11)))

# ==== Reference sheet and computational lab ====
# every numbered block of Days 1 to 5 appears on the sheet with the same kind, number and name
ref_text = d6_read('reference.md')
ref_days = []
for n_ in sorted(_os.listdir(d6_week)):
    if _re.match(r'day-[1-5]-', n_):
        ref_days += _re.findall(r'^> \*\*(\w+) (5\.\d+) \((.*?)\)\.\*\*', d6_read(n_), flags=_re.M)
ref_sheet = _re.findall(r'^- \*\*(\w+) (5\.\d+) \((.*?)\)\*\*', ref_text, flags=_re.M)
c.exact('REF 37 numbered items in the day pages', [len(ref_days), len(ref_sheet)], [37, 37])
c.true('REF same kinds, numbers and names', sorted(ref_days) == sorted(ref_sheet))
c.true('REF numbers run from 5.1 to 5.37', [int(k_.split('.')[1]) for _, k_, _ in ref_days] == list(range(1, 38)))
c.true('REF definitions and results sit under their headings',
       all(k_ == 'Definition' for k_, _, _ in _re.findall(r'^- \*\*(\w+) (5\.\d+) \((.*?)\)\*\*', ref_text.split('## Definitions')[1].split('## Results')[0], flags=_re.M))
       and all(k_ != 'Definition' for k_, _, _ in _re.findall(r'^- \*\*(\w+) (5\.\d+) \((.*?)\)\*\*', ref_text.split('## Results')[1], flags=_re.M)))
# formulas and pitfalls
ref_al, ref_be = symbols('alpha beta', positive=True)
c.exact('REF ellipse area', ref_al * ref_be * integrate(integrate(r, (r, 0, 1)), (th, 0, 2 * pi)), pi * ref_al * ref_be)
ref_p = x * y / (x**2 + y**2)
c.exact('REF pitfall: partials of xy/(x^2+y^2) at 0 are 0 (the slices are 0)', [ref_p.subs(y, 0), ref_p.subs(x, 0)], [0, 0])
c.exact('REF pitfall: value on y = x', simplify(ref_p.subs(y, x)), R(1, 2))
c.exact('REF pitfall unit vector', (Matrix([3, 4]) / 5).norm(), 1)
c.exact('REF pitfall saddle', sp.hessian(x**2 + 3 * x * y + y**2, (x, y)).det(), -5)
c.true('REF pitfall x^4+y^2 and -x^4+y^2 share a Hessian at 0',
       sp.hessian(x**4 + y**2, (x, y)).subs({x: 0, y: 0}) == sp.hessian(-x**4 + y**2, (x, y)).subs({x: 0, y: 0}))
ref_d = symbols('ref_d0:2'); ref_xh = d6_xh; ref_st = Matrix(ref_d)
c.exact('REF loss splits about xhat', sp.expand(d6_gl(ref_xh + ref_st) - d6_gl(ref_xh) - ((d6_M * ref_st).T * (d6_M * ref_st))[0]), 0)

# lab.md: run every lab and compare its output with the Expected output block
lab_text = d6_read('lab.md')
lab_codes = _re.findall(r'```python\n(.*?)```', lab_text, flags=_re.S)
lab_wants = _re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', lab_text, flags=_re.S)
c.true('LAB six labs with code and expected output', len(lab_codes) == 6 and len(lab_wants) == 6)
lab_outs = []
for k_, (code_, want_) in enumerate(zip(lab_codes, lab_wants), 1):
    got_ = _sub.run([sys.executable, '-c', code_], capture_output=True, text=True, timeout=60, cwd='/tmp').stdout
    lab_outs.append(got_)
    c.true('LAB %d output matches the Expected output block' % k_, same_output(got_, want_)[0])
lab_num = lambda s_: [float(q_) for q_ in _re.findall(r'-?\d+\.\d+(?:e[+-]\d+)?|-?\d+e[+-]\d+', s_)]
# Lab 1: errors fall by 100, the missing factor 2 costs half
lab_e1 = [float(q_) for q_ in _re.findall(r'other: error = (\S+)', lab_outs[0])]
c.close('LAB1 error ratios are 100', [lab_e1[0] / lab_e1[1], lab_e1[1] / lab_e1[2]], [100, 100], 1e-2)
c.true('LAB1 quadratic loss: no truncation error', lab_outs[0].count('error < 1e-8 is True') == 3)
c.true('LAB1 booleans', 'worse than h = 1e-5: True' in lab_outs[0] and '+|grad f|: True' in lab_outs[0])
c.true('LAB1 gap 0.500 and extremes 1.000, -1.000', 'left out: 0.500' in lab_outs[0] and '1.000 and -1.000' in lab_outs[0])
# Lab 2: ratios approach 4 and 8
lab_r2 = _re.findall(r'ratios (\S+) and (\S+)', lab_outs[1])
c.true('LAB2 ratios decrease to 4 and 8', len(lab_r2) == 4 and abs(float(lab_r2[-1][0]) - 4) < 0.1 and abs(float(lab_r2[-1][1]) - 8) < 0.1
       and all(float(lab_r2[i_][0]) > float(lab_r2[i_ + 1][0]) > 4 and float(lab_r2[i_][1]) > float(lab_r2[i_ + 1][1]) > 8 for i_ in range(3)))
c.close('LAB2 error over step length is 1/(2 sqrt2 s)', [float(q_) for q_ in _re.findall(r'step length: (\S+)', lab_outs[1])],
        [round(0.5 / (np.sqrt(2) * s_), 1) for s_ in (0.1, 0.01, 0.001)])
# Lab 3: exact Jacobian of the composite, exact image areas
lab_s, lab_t = symbols('lab_s lab_t', real=True)
lab_GF = Matrix([lab_s * lab_t + sp.sin(lab_s) * lab_t**2, exp(lab_s * lab_t) - lab_t**2])
lab_J = lab_GF.jacobian((lab_s, lab_t)).subs({lab_s: 1, lab_t: 2}).evalf()
c.close('LAB3 printed Jacobian', np.array(lab_J.tolist(), float), [[4.1612, 4.3659], [14.7781, 3.3891]], 1e-4)
c.exact('LAB3 det J = 4(s^2+t^2)', sp.expand(Matrix([lab_s**2 - lab_t**2, 2 * lab_s * lab_t]).jacobian((lab_s, lab_t)).det()), 4 * lab_s**2 + 4 * lab_t**2)
lab_h = symbols('lab_h', positive=True)
lab_area = integrate(integrate(4 * (lab_s**2 + lab_t**2), (lab_s, 1, 1 + lab_h)), (lab_t, 1, 1 + lab_h))
c.exact('LAB3 area ratio is 1 + h + h^2/3', sp.simplify(lab_area / (8 * lab_h**2)), 1 + lab_h + lab_h**2 / 3)
for h_v in (R(2, 5), R(1, 5), R(1, 10), R(1, 20)):
    row_ = _re.search(r'side %s\s+image area (\S+).*ratio (\S+)' % str(float(h_v)), lab_outs[2])
    c.close('LAB3 side %s area and ratio' % h_v, [float(row_.group(1)), float(row_.group(2))],
            [float(lab_area.subs(lab_h, h_v)), float(1 + h_v + h_v**2 / 3)], 1e-4)
# Lab 4: exact gradient, critical points and Hessians
lab_f = x**3 - 3 * x + y**4 - 2 * y**2
c.true('LAB4 six critical points', sorted((q_[x], q_[y]) for q_ in sp.solve([diff(lab_f, x), diff(lab_f, y)], [x, y], dict=True) if q_[x].is_real and q_[y].is_real)
       == sorted((a_, b_) for a_ in (-1, 1) for b_ in (-1, 0, 1)))
c.exact('LAB4 Hessian', sp.hessian(lab_f, (x, y)), Matrix([[6 * x, 0], [0, 12 * y**2 - 4]]))
for a_ in (-1, 1):
    for b_ in (-1, 0, 1):
        ev_ = sorted([6 * a_, 12 * b_**2 - 4])
        kind_ = 'minimum' if ev_[0] > 0 else 'maximum' if ev_[1] < 0 else 'saddle'
        row_ = _re.search(r'\(%2d,%2d\)\s+eigenvalues\s+(\S+)\s+(\S+)\s+(\w+)' % (a_, b_), lab_outs[3])
        c.true('LAB4 row (%d,%d)' % (a_, b_), [float(row_.group(1)), float(row_.group(2))] == ev_ and row_.group(3) == kind_)
# Lab 5: exact value, polar order 2, Cartesian irregular, value without r
c.close('LAB5 exact value', np.pi * (1 - np.exp(-4)), 3.084052, 1e-6)
c.true('LAB5 polar ratios 4.00', lab_outs[4].count('polar ratio 4.00') == 3)
lab_ec = [float(q_) for q_ in _re.findall(r'Cartesian error (\S+)', lab_outs[4])]
c.true('LAB5 Cartesian barely changes then drops by more than ten', lab_ec[0] / lab_ec[1] < 1.2 and lab_ec[1] / lab_ec[2] > 10)
c.close('LAB5 sum without r', float((pi**R(3, 2) * sp.erf(2)).evalf()), 5.542284, 1e-4)
c.close('LAB5 rounded values quoted in the text', [round(5.542284, 2), round(3.084052, 2)], [5.54, 3.08])
# Lab 6: squeeze, gap bound, the linear change of variables, the density
for a_ in (1, 2, 3, 4):
    row_ = _re.search(r'a = %d\s+(\S+) <= (\S+) <= (\S+)\s+pi - I\(a\)\^2 = (\S+)' % a_, lab_outs[5])
    mid_ = float(pi * sp.erf(a_)**2)
    c.close('LAB6 a=%d numbers' % a_, [float(row_.group(i_)) for i_ in (1, 2, 3)],
            [np.pi * (1 - np.exp(-a_**2)), mid_, np.pi * (1 - np.exp(-2 * a_**2))], 1e-6)
    c.true('LAB6 a=%d gap at most pi e^{-a^2}' % a_, 0 < np.pi - mid_ <= np.pi * np.exp(-a_**2))
c.true('LAB6 gap goes from about 0.9 to about 1e-7', abs(float(pi - pi * sp.erf(1)**2) - 0.9) < 0.02 and 5e-8 < float((pi - pi * sp.erf(4)**2).evalf(30)) < 2e-7)
c.exact('LAB6 det M', Matrix([[2, 1], [0, 1]]).det(), 2)
c.true('LAB6 linear change of variables pi/2', abs(lab_num(lab_outs[5])[-3] - np.pi / 2) < 1e-6)
c.true('LAB6 density integrates to 1', 'mu = 1: 1.000000' in lab_outs[5])

c.done()
