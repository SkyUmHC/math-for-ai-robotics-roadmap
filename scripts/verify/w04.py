"""Verification for Week 4. Every number in the new lesson material is recomputed here."""
import math
from fractions import Fraction
import numpy as np, sympy as sp
from _check import Checker
c = Checker(4)
R = sp.Rational
x = sp.symbols('x')

def rel(label, got, want, tol=0.006):
    """Relative comparison, for quantities of very different size (errors, bounds)."""
    g, w = np.atleast_1d(np.asarray(got, dtype=float)), np.atleast_1d(np.asarray(want, dtype=float))
    c.true(label, g.shape == w.shape and bool(np.all(np.abs(g - w) <= tol * np.abs(w))))

def taylor_err(f, a, h, n):
    """True value minus the degree-n Taylor polynomial of f about a, evaluated at a+h (sympy, exact)."""
    p = sum(sp.diff(f, x, k).subs(x, a) / sp.factorial(k) * h ** k for k in range(n + 1))
    return sp.N(f.subs(x, a + h) - p, 30)

# ======================================================================== Day 1
f = x ** R(1, 3)
c.exact('D1 f prime(8)', sp.diff(f, x).subs(x, 8), R(1, 12))
c.exact('D1 f double prime(8)', sp.diff(f, x, 2).subs(x, 8), -R(1, 144))
lin = 2 + R(3, 10) / 12
quad = lin + R(1, 2) * (-R(1, 144)) * R(9, 100)
c.exact('D1 ex1 linear estimate', lin, R(81, 40))
c.exact('D1 ex1 curvature term', R(1, 2) * (-R(1, 144)) * R(9, 100), -R(1, 3200))
c.close('D1 ex1 quadratic estimate', float(quad), 2.0246875)
true = 8.3 ** (1 / 3)
c.close('D1 ex1 true value', true, 2.024694, 1e-6)
c.close('D1 ex1 linear error', true - float(lin), -3.06e-4, 1e-6)   # true minus estimate is negative
c.true('D1 ex1 linear estimate too large', float(lin) > true)
c.close('D1 ex1 quadratic error', true - float(quad), 6.35e-6, 1e-7)
c.true('D1 ex1 improvement about fifty times', 45 < abs(true - float(lin)) / abs(true - float(quad)) < 52)
# example 2: ln at 1
f2 = sp.log(x)
c.exact('D1 ln prime(1)', sp.diff(f2, x).subs(x, 1), 1)
c.exact('D1 ln double prime(1)', sp.diff(f2, x, 2).subs(x, 1), -1)
c.exact('D1 ln triple prime(1)', sp.diff(f2, x, 3).subs(x, 1), 2)
E = {}
for h in (R(1, 5), R(1, 10)):
    ex = math.log(1 + float(h))
    E[h] = (ex - float(h), ex - (float(h) - float(h) ** 2 / 2))
c.close('D1 ln 1.2', math.log(1.2), 0.182322, 1e-6)
c.close('D1 ln 1.1', math.log(1.1), 0.095310, 1e-6)
c.close('D1 table linear 0.2', E[R(1, 5)][0], -1.77e-2, 1e-4)
c.close('D1 table quad 0.2', E[R(1, 5)][1], 2.32e-3, 1e-5)
c.close('D1 table linear 0.1', E[R(1, 10)][0], -4.69e-3, 1e-5)
c.close('D1 table quad 0.1', E[R(1, 10)][1], 3.10e-4, 1e-6)
c.close('D1 linear ratio 3.8', E[R(1, 5)][0] / E[R(1, 10)][0], 3.77, 0.01)
c.close('D1 quadratic ratio 7.5', E[R(1, 5)][1] / E[R(1, 10)][1], 7.48, 0.01)
# python block: ratios settle at -1/2 and 1/3
h = 0.001
c.close('D1 e1/h^2 tends to -1/2', (math.log1p(h) - h) / h ** 2, -0.5, 1e-3)
c.close('D1 e2/h^3 tends to 1/3', (math.log1p(h) - (h - h * h / 2)) / h ** 3, 1 / 3, 1e-3)
c.close('D1 ln3 against tangent', (math.log(3), 2.0), (1.0986, 2.0), 1e-4)
# tanh gain
t = sp.tanh(x)
c.exact('D1 tanh derivative identity', sp.simplify(sp.diff(t, x) - (1 - t ** 2)), 0)
sl = lambda a: 1 - math.tanh(a) ** 2
c.close('D1 tanh slope 0', sl(0), 1)
c.close('D1 tanh slope 2', sl(2), 0.0707, 1e-4)
c.close('D1 tanh slope 3', sl(3), 0.0099, 5e-5)
c.close('D1 tanh slope 4', sl(4), 0.0013, 5e-5)
c.close('D1 gain at x=3 times 0.1', sl(3) * 0.1, 0.001, 1e-4)
c.true('D1 ten stages', 2.9e-12 < sl(2) ** 10 < 3.2e-12)

# formal layer (Definitions 4.1-4.4, Proposition 4.5, Theorem 4.6)
c.close('D1 Prop 4.5 prediction -h^2/2 at h=0.1 against the table', (-0.5 * 0.1 ** 2, E[R(1, 10)][0]), (-5e-3, -4.69e-3), 1e-5)
fq = sp.Function('fq')
c.exact('D1 Def 4.4: Q has value, slope and curvature of f at a', sp.Matrix([sp.diff(fq(1) + sp.Symbol('d1') * x + sp.Symbol('d2') / 2 * x ** 2, x, j).subs(x, 0) for j in range(3)]), sp.Matrix([fq(1), sp.Symbol('d1'), sp.Symbol('d2')]))
c.exact('D1 Thm 4.6 chain rule on tanh(tanh x)', sp.diff(sp.tanh(sp.tanh(x)), x) - (1 - sp.tanh(sp.tanh(x)) ** 2) * (1 - sp.tanh(x) ** 2), 0)
# practice
g = 1 / x
c.exact('D1 A1 f prime', sp.diff(g, x).subs(x, 2), -R(1, 4))
c.exact('D1 A1 f double prime', sp.diff(g, x, 2).subs(x, 2), R(1, 4))
c.exact('D1 A1 linear', R(1, 2) - R(1, 4) * R(1, 10), R(19, 40))
c.exact('D1 A1 quadratic', R(19, 40) + R(1, 2) * R(1, 4) * R(1, 100), R(381, 800))
c.close('D1 A1 true', 1 / 2.1, 0.476190, 1e-6)
c.close('D1 A1 errors', (1 / 2.1 - 0.475, 1 / 2.1 - 0.47625), (1.19e-3, -5.95e-5), 1e-5)
c.exact('D1 A2 cos prime(0)', sp.diff(sp.cos(x), x).subs(x, 0), 0)
c.exact('D1 A2 cos double prime(0)', sp.diff(sp.cos(x), x, 2).subs(x, 0), -1)
c.close('D1 A2 true', math.cos(0.2), 0.980067, 1e-6)
c.close('D1 A2 errors', (math.cos(0.2) - 1, math.cos(0.2) - 0.98), (-1.99e-2, 6.66e-5), 1e-4)
r = sp.symbols('r')
c.exact('D1 B1 linear estimate', sp.diff(sp.pi * r ** 2, r).subs(r, 5) * R(1, 10), sp.pi)
c.exact('D1 B1 exact change', sp.pi * (R(51, 10) ** 2 - 25), sp.pi * R(101, 100))
c.close('D1 B1 numbers', (float(sp.pi), float(sp.pi * R(101, 100)), float(sp.pi * R(1, 100))), (3.1416, 3.1730, 0.0314), 1e-4)
c.exact('D1 B1 quadratic term closes the gap', sp.pi * R(101, 100) - sp.pi, R(1, 2) * 2 * sp.pi * R(1, 100))
u = math.tanh(1)
gp = (1 - math.tanh(u) ** 2) * (1 - math.tanh(1) ** 2)
c.close('D1 C1 u', u, 0.761594, 1e-6)
c.close('D1 C1 factors', (1 - math.tanh(u) ** 2, 1 - math.tanh(1) ** 2), (0.587817, 0.419974), 1e-6)
c.close('D1 C1 g prime', gp, 0.2469, 1e-4)
c.close('D1 C1 g(1)', math.tanh(u), 0.642015, 1e-6)
est = math.tanh(u) + 0.05 * gp
c.close('D1 C1 estimate', est, 0.654358, 1e-6)
c.close('D1 C1 true', math.tanh(math.tanh(1.05)), 0.653742, 1e-6)
c.close('D1 C1 error', math.tanh(math.tanh(1.05)) - est, -6.2e-4, 2e-5)
c.true('D1 D1 ln1.2 below 1', math.log(1.2) < 1 and 1.2 > 1)
c.exact('D1 D1 quad estimate', R(1, 5) - R(1, 2) * R(1, 25), R(9, 50))
c.close('D1 D1 true', math.log(1.2), 0.1823, 1e-4)
c.close('D1 E1', (3 - 0.5 * 0.2 + 0.5 * 0.4 * 0.04, 3 + 0.5 * 0.1 + 0.5 * 0.4 * 0.01), (2.908, 3.052))
c.exact('D1 self-test 2: derivatives of e^-x at 0', sp.Matrix([sp.exp(-x).subs(x, 0), sp.diff(sp.exp(-x), x).subs(x, 0), sp.diff(sp.exp(-x), x, 2).subs(x, 0)]), sp.Matrix([1, -1, 1]))
c.close('D1 self-test 5 gains', 0.3 * 0.2, 0.06)
c.exact('D1 go-further: x^3 quadratic error at a=1 is h^3', sp.expand((1 + x) ** 3 - (1 + 3 * x + 3 * x ** 2)), x ** 3)
sig = lambda z: 1 / (1 + math.exp(-z))
c.close('D1 go-further: logistic slope identity', (sig(5.0001) - sig(4.9999)) / 0.0002, sig(5) * (1 - sig(5)), 1e-6)
c.true('D1 go-further: logistic slope at 5 is smaller than tanh slope at 2 (0.0066 < 0.0707)', sig(5) * (1 - sig(5)) < sl(2))
# figure data
c.close('D1 figure slopes tanh', (sl(0), sl(2), sl(4)), (1, 0.07065, 0.001341), 1e-4)

# ======================================================================== Day 2
from math import factorial as F
k = sp.symbols('k')
for n in range(0, 7):                      # coefficient rule: k-th derivative of x^k is k!
    c.exact('D2 derivative of x^%d' % n, sp.diff(x ** n, x, n), sp.factorial(n))
c.close('D2 e series at 1', (sum(1 / F(j) for j in range(6)), math.e), (2.71667, 2.71828), 1e-4)
c.exact('D2 sinh derivative cycle', sp.Matrix([sp.diff(sp.sinh(x), x, j).subs(x, 0) for j in range(6)]), sp.Matrix([0, 1, 0, 1, 0, 1]))
c.exact('D2 cosh derivative cycle', sp.Matrix([sp.diff(sp.cosh(x), x, j).subs(x, 0) for j in range(6)]), sp.Matrix([1, 0, 1, 0, 1, 0]))
c.exact('D2 sinh series', sp.series(sp.sinh(x), x, 0, 7).removeO(), x + x ** 3 / 6 + x ** 5 / 120)
c.exact('D2 cosh series', sp.series(sp.cosh(x), x, 0, 6).removeO(), 1 + x ** 2 / 2 + x ** 4 / 24)
s3 = 0.4 + 0.4 ** 3 / 6 + 0.4 ** 5 / 120
c.close('D2 ex1 sinh estimate', s3, 0.410752, 1e-6)
c.close('D2 ex1 sinh true', math.sinh(0.4), 0.4107523, 1e-7)
c.close('D2 ex1 error and next term', (math.sinh(0.4) - s3, 0.4 ** 7 / F(7)), (3.2e-7, 3.3e-7), 2e-8)
c.exact('D2 ln(1+x) series', sp.series(sp.log(1 + x), x, 0, 5).removeO(), x - x ** 2 / 2 + x ** 3 / 3 - x ** 4 / 4)
c.exact('D2 ln derivatives at 0', sp.Matrix([sp.diff(sp.log(1 + x), x, j).subs(x, 0) for j in range(1, 5)]), sp.Matrix([1, -1, 2, -6]))
l4 = -0.1 - 0.005 - 0.1 ** 3 / 3 - 0.1 ** 4 / 4
c.close('D2 ex2 ln0.9 estimate', l4, -0.1053583, 1e-7)
c.close('D2 ex2 ln0.9 true and error', (math.log(0.9), math.log(0.9) - l4), (-0.1053605, -2.2e-6), 1e-7)
ps = np.cumsum([(-1) ** (j + 1) * 1.5 ** j / j for j in range(1, 9)])
c.close('D2 ln(1+x) partial sums at 1.5', ps, [1.5, 0.375, 1.5, 0.234375, 1.753125, -0.1453125, 2.2955357, -0.9080776], 1e-6)
c.close('D2 ln2.5', math.log(2.5), 0.916, 1e-3)
c.close('D2 ratio of terms', (3 ** 5 / F(5)) / (3 ** 4 / F(4)), 3 / 5)
c.close('D2 peak term x=10', 10 ** 10 / F(10), 2755.7, 1e-2)
c.true('D2 peak of x^k/k! is at k = x for x=10', max(range(30), key=lambda j: 10 ** j / F(j)) in (9, 10))
e4 = 1 - 0.25 + 0.5 ** 4 / 2 - 0.5 ** 6 / 6
c.close('D2 e^(-x^2) at 0.5', (e4, math.exp(-0.25)), (0.778646, 0.778801), 1e-6)
c.exact('D2 e^(-x^2) series', sp.series(sp.exp(-x ** 2), x, 0, 8).removeO(), 1 - x ** 2 + x ** 4 / 2 - x ** 6 / 6)
c.exact('D2 integral of x^2k', sp.integrate(x ** 6, (x, 0, 1)), R(1, 7))
g5 = sum(R((-1) ** j, F(j) * (2 * j + 1)) for j in range(5))
g12 = sum(R((-1) ** j, F(j) * (2 * j + 1)) for j in range(12))
c.exact('D2 first terms 1 - 1/3 + 1/10 - 1/42', sum(R((-1) ** j, F(j) * (2 * j + 1)) for j in range(4)), 1 - R(1, 3) + R(1, 10) - R(1, 42))
c.close('D2 integral, 5 terms', float(g5), 0.74749, 1e-5)
c.close('D2 integral, 12 terms', float(g12), 0.746824, 1e-6)
from scipy.integrate import quad
true_int = quad(lambda t: math.exp(-t * t), 0, 1)[0]
c.close('D2 integral true', true_int, 0.746824, 1e-6)
c.close('D2 integral 5-term error and next term', (float(g5) - true_int, -1 / 1320), (6.6e-4, -7.6e-4), 1e-5)
pw = [1, sp.I, -1, -sp.I]
c.exact('D2 powers of i cycle', sp.Matrix([sp.I ** j for j in range(8)]), sp.Matrix(pw + pw))
c.exact('D2 self-test i^6, i^11', sp.Matrix([sp.I ** 6, sp.I ** 11]), sp.Matrix([-1, -sp.I]))
c.exact('D2 e^(2x) series', sp.series(sp.exp(2 * x), x, 0, 4).removeO(), 1 + 2 * x + 2 * x ** 2 + R(4, 3) * x ** 3)

# formal layer (Definition 4.7, Propositions 4.8-4.9, Lemmas 4.10-4.11)
c.exact('D2 Prop 4.9 ln(1+x) k-th derivative formula, k=1..8', sp.Matrix([sp.simplify(sp.diff(sp.log(1 + x), x, j) - (-1) ** (j - 1) * sp.factorial(j - 1) * (1 + x) ** (-j)) for j in range(1, 9)]), sp.zeros(8, 1))
c.exact('D2 Prop 4.9 ln(1+x) series through x^8', sp.series(sp.log(1 + x), x, 0, 9).removeO(), sum((-1) ** (j + 1) * x ** j / j for j in range(1, 9)))
c.exact('D2 Prop 4.9 sinh and cosh series through x^9', sp.series(sp.sinh(x) + sp.cosh(x), x, 0, 10).removeO(), sum(x ** j / sp.factorial(j) for j in range(10)))
c.exact('D2 Prop 4.8: k-th derivative of (x-a)^k at a is k!', sp.Matrix([sp.diff((x - 3) ** j, x, j) for j in range(6)]), sp.Matrix([sp.factorial(j) for j in range(6)]))
c.close('D2 ln terms at x=1.5: ratio at k=2 is 1', 1.5 * 2 / 3, 1.0)
c.true('D2 ln terms at x=1.5 increase from k=3 on', all(1.5 ** (j + 1) / (j + 1) > 1.5 ** j / j for j in range(3, 60)) and 1 / (1.5 - 1) == 2)
c.true('D2 Lemma 4.11 inequality, x=10, K=20', all(10 ** j / F(j) <= 0.5 ** (j - 20) * 10 ** 20 / F(20) for j in range(20, 80)))
c.true('D2 Lemma 4.11 inequality, x=-3.5, K=7', all(3.5 ** j / F(j) <= 0.5 ** (j - 7) * 3.5 ** 7 / F(7) + 1e-300 for j in range(7, 80)))
# practice
c1 = 1 + 0.18 + 0.6 ** 4 / 24
c.close('D2 A1', (c1, math.cosh(0.6), math.cosh(0.6) - c1, 0.6 ** 6 / F(6)), (1.1854, 1.185465, 6.5e-5, 6.5e-5), 1e-6)
c.exact('D2 A2 series', sp.series(sp.exp(-x ** 2 / 2), x, 0, 8).removeO(), 1 - x ** 2 / 2 + x ** 4 / 8 - x ** 6 / 48)
c.close('D2 A2 value', (1 - 0.5 + 0.125 - 1 / 48, math.exp(-0.5)), (0.604167, 0.606531), 1e-6)
c.close('D2 B1', (-0.1 - 0.01 / 2 - 0.001 / 3 - 0.0001 / 4, math.log(0.9)), (-0.1053583, -0.1053605), 1e-7)
h = 0.2
t3 = math.e * (1 + h + h * h / 2 + h ** 3 / 6)
c.close('D2 C1', (math.e * (1 + 0.2 + 0.02 + 0.2 ** 3 / 6), t3, math.exp(1.2), math.exp(1.2) - t3, math.e * h ** 4 / 24), (3.31993, 3.31993, 3.320117, 1.9e-4, 1.8e-4), 1e-5)
c.close('D2 C1 factor', 1 + 0.2 + 0.02 + 0.2 ** 3 / 6, 1.221333, 1e-6)
c.close('D2 D1', (1 + 0.5 + 0.25, math.cosh(1), 1 + 0.5 + 1 / 24), (1.75, 1.5431, 1.5417), 1e-4)
p5 = sp.series(sp.exp(x), x, 0, 5).removeO() * sp.series(sp.exp(-x), x, 0, 5).removeO()
c.exact('D2 go-further: e^x e^-x agrees with 1 through x^4', sp.expand(p5).coeff(x, 1) + sp.expand(p5).coeff(x, 2) + sp.expand(p5).coeff(x, 3) + sp.expand(p5).coeff(x, 4), 0)

# ======================================================================== Day 3
# integral form of the remainder, checked exactly for e^x, n = 3, at x = 1
n_ = 3
t_ = sp.symbols('t')
Rint = sp.integrate(sp.exp(t_) * (1 - t_) ** n_ / sp.factorial(n_), (t_, 0, 1))
c.exact('D3 integral form for e^x, n=3, x=1', Rint, sp.E - sum(R(1, F(j)) for j in range(n_ + 1)))
c.exact('D3 integral of (x-t)^n/n!', sp.integrate((1 - t_) ** 5 / sp.factorial(5), (t_, 0, 1)), R(1, F(6)))
fs = sp.sin(t_)
Rsin = sp.integrate(sp.diff(fs, t_, 4) * (2 - t_) ** 3 / sp.factorial(3), (t_, 0, 2))
c.exact('D3 integral form for sin, n=3, x=2', sp.simplify(Rsin - (sp.sin(2) - (2 - R(8, 6)))), 0)
# example 1: cos 0.8
T4 = 1 - 0.32 + 0.8 ** 4 / 24
c.close('D3 ex1 T4 and true', (T4, math.cos(0.8)), (0.697067, 0.696707), 1e-6)
act = math.cos(0.8) - T4
c.close('D3 ex1 actual error', act, -3.60e-4, 1e-6)
c.close('D3 ex1 bounds', (0.8 ** 5 / F(5), 0.8 ** 6 / F(6)), (2.73e-3, 3.64e-4), 1e-5)
c.close('D3 ex1 ratios', (0.8 ** 5 / F(5) / abs(act), 0.8 ** 6 / F(6) / abs(act)), (7.6, 1.012), 5e-3)
c.exact('D3 cos T4 = T5', sp.series(sp.cos(x), x, 0, 6).removeO(), sp.series(sp.cos(x), x, 0, 5).removeO())
# example 2: e^x on [0,2]
bd = {n: math.e ** 2 * 2 ** (n + 1) / F(n + 1) for n in range(10, 14)}
c.close('D3 ex2 M', math.e ** 2, 7.389, 1e-3)
rel('D3 ex2 table', [bd[10], bd[11], bd[12], bd[13]], [3.8e-4, 6.3e-5, 9.7e-6, 1.4e-6], 0.02)
c.true('D3 ex2 first passing degree is 12', bd[11] > 1e-5 >= bd[12])
act12 = sp.N(sp.exp(2) - sum(sp.Integer(2) ** j / sp.factorial(j) for j in range(13)), 20)
c.close('D3 ex2 actual error at 2, n=12', float(act12), 1.5e-6, 5e-8)
c.true('D3 ex2 bound about 6 times the error', 6 < bd[12] / float(act12) < 7)
# max over [0,2] of the error is at x = 2 (error increasing)
xs_ = np.linspace(0, 2, 201)
errs = [float(sp.N(sp.exp(sp.Float(v)) - sum(sp.Float(v) ** j / sp.factorial(j) for j in range(13)), 20)) for v in xs_[::20]]
c.true('D3 ex2 error increases with x', all(errs[i] <= errs[i + 1] for i in range(len(errs) - 1)))
# example 3 / section 7
c.close('D3 e^{-1} T3 and error', (1 - 1 + 0.5 - 1 / 6, math.exp(-1) - (1 / 3)), (1 / 3, 0.034546), 1e-6)
r_ = math.log(2) / 2
c.close('D3 range reduction', (r_, math.exp(r_)), (0.3466, 1.4142), 1e-4)
rel('D3 range reduction bounds', (math.exp(r_) * r_ ** 6 / F(6), math.exp(r_) * r_ ** 8 / F(8)), (3.4e-6, 7.3e-9), 0.01)
# the extra-degree trick for sine: degree 7 polynomial bound
# practice
c.close('D3 A1', (0.3 ** 5 / F(5), math.sin(0.3) - 0.2955, math.sin(0.3)), (2.025e-5, 2.02e-5, 0.295520), 1e-6)
e4 = sum(0.5 ** j / F(j) for j in range(5))
c.close('D3 A2', (math.exp(0.5) * 0.5 ** 5 / F(5), e4, math.exp(0.5), math.exp(0.5) - e4), (4.29e-4, 1.648438, 1.648721, 2.84e-4), 1e-6)
c.close('D3 A2 e^(1/2)', math.exp(0.5), 1.6487, 1e-4)
c.close('D3 B1 bounds', [1 / F(7), 1 / F(8), 1 / F(9)], [2.0e-4, 2.5e-5, 2.8e-6], 1e-5)
c.true('D3 B1 smallest even degree is 8', 1 / F(8) > 1e-5 >= 1 / F(9))
c.exact('D3 C1 f^(5)', sp.diff(sp.log(1 + x), x, 5), 24 / (1 + x) ** 5)
c.exact('D3 C1 M', (24 / (1 + x) ** 5).subs(x, 0), 24)
tl = 0.1 - 0.005 + 0.1 ** 3 / 3 - 0.1 ** 4 / 4
c.close('D3 C1', (24 * 0.1 ** 5 / 120, tl, math.log(1.1), math.log(1.1) - tl), (2.0e-6, 0.095308, 0.095310, 1.85e-6), 1e-6)
c.close('D3 D1', (math.e - 2.5, 1 / 6, math.e / 6), (0.2183, 0.1667, 0.4530), 1e-4)
c.true('D3 D1 student bound fails and correct bound holds', math.e - 2.5 > 1 / 6 and math.e - 2.5 < math.e / 6)
c.close('D3 E1', (math.e / F(18), math.e / F(19), 2.0 ** -53), (4.2e-16, 2.2e-17, 1.1e-16), 1e-17)
c.true('D3 E1 degree 18 is the first below u', math.e / F(18) > 2.0 ** -53 > math.e / F(19))
c.close('D3 self-test 2', math.e / F(4), 0.1133, 1e-4)
c.true('D3 go-further: x^(n+1)/(n+1) grows for x>1', all((1.5 ** (n + 2) / (n + 2)) > (1.5 ** (n + 1) / (n + 1)) for n in range(4, 30)))

# formal layer (Definition 4.13, Theorems 4.14, 4.15, 4.18, Corollaries 4.16, 4.17, 4.19, Proposition 4.20)
ff, tt, xx_, KK = sp.Function('ff'), sp.symbols('tt'), sp.symbols('xx_'), sp.symbols('KK')
for nn in (0, 1, 3):
    phi = ff(xx_) - sum(sp.diff(ff(tt), tt, j) / sp.factorial(j) * (xx_ - tt) ** j for j in range(nn + 1)) - KK * (xx_ - tt) ** (nn + 1) / sp.factorial(nn + 1)
    c.exact('D3 Thm 4.15 telescoping derivative, n=%d' % nn, sp.simplify(sp.diff(phi, tt) - (KK - sp.diff(ff(tt), tt, nn + 1)) * (xx_ - tt) ** nn / sp.factorial(nn)), 0)
    c.exact('D3 Thm 4.15 phi(x)=0, n=%d' % nn, phi.subs(tt, xx_).doit(), 0)
cL = math.log(24 * (math.e - 8 / 3))
c.true('D3 Thm 4.15 for e^x, n=3, x=1: c = ln(24 R_3(1)) lies in (0,1)', 0 < cL < 1)
c.close('D3 Cor 4.17 for e^h, n=2: R_2(h)/h^3 near 1/6', (math.exp(1e-3) - 1 - 1e-3 - 0.5e-6) / 1e-9, 1 / 6, 1e-3)
c.close('D3 integral of e^-x^2: bound 1/(12! 25)', 1 / (F(12) * 25), 8.4e-11, 1e-12)
c.exact('D3 integral of x^(2n+2)/(n+1)! over [0,1] for n=11', sp.integrate(x ** 24 / sp.factorial(12), (x, 0, 1)), R(1, F(12) * 25))
c.true('D3 twelve-term error below the bound', abs(float(g12) - true_int) <= 1 / (F(12) * 25))
NN = 9
Sp = sp.expand(sum((sp.I * x) ** j / sp.factorial(j) for j in range(NN + 1)))
c.exact('D3 Cor 4.19 real part of partial sum = cos polynomial', sp.re(Sp.subs(x, sp.Symbol('y', real=True))).subs(sp.Symbol('y', real=True), x), sp.series(sp.cos(x), x, 0, NN + 1).removeO())
c.exact('D3 Cor 4.19 imaginary part of partial sum = sin polynomial', sp.im(Sp.subs(x, sp.Symbol('y', real=True))).subs(sp.Symbol('y', real=True), x), sp.series(sp.sin(x), x, 0, NN + 1).removeO())
c.true('D3 Prop 4.20 cos 0.8: actual error at most the first omitted term 0.8^6/6!', abs(act) <= 0.8 ** 6 / F(6))
c.true('D3 Prop 4.20 sin and cos terms decrease for x=1', all(1 / F(2 * j + 1) >= 1 / F(2 * j + 3) and 1 / F(2 * j) >= 1 / F(2 * j + 2) for j in range(20)))

# ======================================================================== Day 4
def trap(f, a, b, n):
    xx = np.linspace(a, b, n + 1); hh = (b - a) / n; y = f(xx)
    return hh * (y.sum() - (y[0] + y[-1]) / 2)

def simp(f, a, b, n):
    xx = np.linspace(a, b, n + 1); hh = (b - a) / n; y = f(xx)
    return hh / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())

def mid(f, a, b, n):
    hh = (b - a) / n
    return hh * f(a + hh * (np.arange(n) + 0.5)).sum()

def lft(f, a, b, n):
    hh = (b - a) / n
    return hh * f(a + hh * np.arange(n)).sum()

# Simpson weights from the parabola, symbolic
f0, f1, f2, hs, al, be = sp.symbols('f0 f1 f2 hs al be')
sol = sp.solve([f1 - al * hs + be * hs ** 2 - f0 + f1 - f1, f1 + al * hs + be * hs ** 2 - f2], [al, be], dict=True)[0]
par = f1 + sol[al] * x + sol[be] * x ** 2
c.exact('D4 parabola beta', sol[be], (f0 - 2 * f1 + f2) / (2 * hs ** 2))
c.exact('D4 Simpson weights', sp.simplify(sp.integrate(par, (x, -hs, hs)) - hs / 3 * (f0 + 4 * f1 + f2)), 0)
c.exact('D4 g integral h^3/12', sp.integrate(sp.Rational(1, 2) * (x - 0) * (sp.Symbol('H') - x), (x, 0, sp.Symbol('H'))), sp.Symbol('H') ** 3 / 12)
# one-panel trapezoid identity I - T = -int g f'' checked exactly for f = e^x on [0,1]
gg = sp.Rational(1, 2) * x * (1 - x)
c.exact('D4 I - T = -int g f\'\' (e^x on [0,1])', sp.integrate(sp.exp(x), (x, 0, 1)) - sp.Rational(1, 2) * (1 + sp.E), -sp.integrate(gg * sp.exp(x), (x, 0, 1)))
c.exact('D4 g derivative at ends', sp.Matrix([sp.diff(sp.Rational(1, 2) * (x - 2) * (5 - x), x).subs(x, 2), sp.diff(sp.Rational(1, 2) * (x - 2) * (5 - x), x).subs(x, 5)]), sp.Matrix([R(3, 2), -R(3, 2)]))
c.exact('D4 Simpson on x^4', sp.integrate(x ** 4, (x, -hs, hs)) - hs / 3 * (hs ** 4 + 0 + hs ** 4), -4 * hs ** 5 / 15)
c.exact('D4 x^4 error is -h^5/90 f4', -4 * hs ** 5 / 15 - (-hs ** 5 / 90 * 24), 0)
c.exact('D4 Simpson exact for x^3', sp.integrate(x ** 3, (x, -hs, hs)) - hs / 3 * (-hs ** 3 + 0 + hs ** 3), 0)
c.true('D4 Simpson weights sum 3n', all(1 + 4 * (n // 2) + 2 * (n // 2 - 1) + 1 == 3 * n for n in range(2, 40, 2)))
# worked example 1: sin on [0, pi]
Tn4 = trap(np.sin, 0, np.pi, 4); Sn4 = simp(np.sin, 0, np.pi, 4); Tn2 = trap(np.sin, 0, np.pi, 2)
c.close('D4 ex1 T4', (Tn4, np.pi / 4 * (1 + math.sqrt(2)), 2 - Tn4), (1.8961, 1.8961, 0.1039), 1e-4)
c.close('D4 ex1 S4 and error', (Sn4, 2 - Sn4), (2.0046, -0.0046), 1e-4)
c.close('D4 ex1 bound', math.pi * (math.pi / 4) ** 2 / 12, 0.1615, 1e-4)
c.close('D4 ex1 identity', ((4 * Tn4 - Tn2) / 3, Tn2, Sn4), (Sn4, math.pi / 2, Sn4), 1e-12)
c.close('D4 ex1 identity numbers', (4 * 1.8961 - 1.5708) / 3, 2.0046, 1e-4)
c.close('D4 ex1 simpson hand sum', np.pi / 12 * (4 * 0.70710678 + 2 + 4 * 0.70710678), Sn4, 1e-6)
# table: int e^x on [0,1]
ex = math.e - 1
tab = {n: (abs(lft(np.exp, 0, 1, n) - ex), abs(mid(np.exp, 0, 1, n) - ex), abs(trap(np.exp, 0, 1, n) - ex), abs(simp(np.exp, 0, 1, n) - ex)) for n in (2, 4, 8, 16)}
rel('D4 table n=2', tab[2], (3.94e-1, 1.78e-2, 3.56e-2, 5.79e-4))
rel('D4 table n=4', tab[4], (2.06e-1, 4.47e-3, 8.94e-3, 3.70e-5))
rel('D4 table n=8', tab[8], (1.05e-1, 1.12e-3, 2.24e-3, 2.33e-6))
rel('D4 table n=16', tab[16], (5.31e-2, 2.80e-4, 5.59e-4, 1.46e-7))
rat = [tab[8][j] / tab[16][j] for j in range(4)]
c.close('D4 ratios 8 to 16', rat, [1.98, 4.00, 4.00, 16.0], 2e-2)
c.close('D4 orders p', [math.log2(r_) for r_ in rat], [0.99, 2.0, 2.0, 4.0], 2e-2)
c.close('D4 trapezoid is twice the midpoint', tab[16][2] / tab[16][1], 2.0, 1e-2)
c.true('D4 midpoint and trapezoid errors have opposite signs', (ex - mid(np.exp, 0, 1, 16)) > 0 > (ex - trap(np.exp, 0, 1, 16)))
c.close('D4 left error formula (h/2)(f(b)-f(a))', 1 / 16 / 2 * (math.e - 1), 0.0537, 1e-4)
c.close('D4 midpoint predicted vs actual', ((1 / 16) ** 2 / 24 * (math.e - 1), tab[16][1]), (2.797e-4, 2.797e-4), 2e-6)
c.close('D4 trapezoid predicted vs actual', ((1 / 16) ** 2 / 12 * (math.e - 1), tab[16][2]), (5.59e-4, 5.59e-4), 2e-6)
c.close('D4 simpson predicted vs actual n=4', ((1 / 4) ** 4 / 180 * (math.e - 1), tab[4][3]), (3.73e-5, 3.70e-5), 1e-6)
# example 2
hT = math.sqrt(1e-4 * 12 / math.e); hS = (1e-4 * 180 / math.e) ** 0.25
c.close('D4 ex2 h bounds', (hT, hS, 1 / hT, 1 / hS), (0.0210, 0.285, 47.6, 3.5), 6e-3)
c.close('D4 ex2 constants', (1e-4 * 12 / math.e, 1e-4 * 180 / math.e), (4.41e-4, 6.62e-3), 1e-5)
c.true('D4 ex2 n=48 and 4 meet the bounds', math.e / 12 / 48 ** 2 <= 1e-4 < math.e / 12 / 47 ** 2 and math.e / 180 / 4 ** 4 <= 1e-4 < math.e / 180 / 2 ** 4)
c.close('D4 ex2 actual errors', (abs(trap(np.exp, 0, 1, 48) - ex), abs(simp(np.exp, 0, 1, 4) - ex)), (6.2e-5, 3.7e-5), 1e-6)
c.close('D4 ex2 evaluations', (48 + 1, 4 + 1), (49, 5))
# example 3
c.exact('D4 ex3 Simpson x^3', R(1, 3) * (0 + 4 * 1 + 8), 4)
c.exact('D4 ex3 trapezoid x^3 n=2', 1 * (R(0, 1) + 1 + R(8, 2)), 5)
c.close('D4 ex3 bound', 2 * 1 * 12 / 12, 2)
# floor
s2048 = abs(simp(np.exp, 0, 1, 2048) - ex)
c.true('D4 floor: Simpson error at n=2048 is a few 1e-16', 2e-16 < s2048 < 2e-15)
c.close('D4 floor value', s2048, 6.7e-16, 2e-16)
c.true('D4 floor: Simpson error at n=8192 is zero or tiny', abs(simp(np.exp, 0, 1, 8192) - ex) < 5e-16)
c.true('D4 sqrt: trapezoid slower than h^2', abs(trap(np.sqrt, 0, 1, 64) - 2 / 3) / abs(trap(np.sqrt, 0, 1, 128) - 2 / 3) < 3.0)
# python block ratios
e_ = [abs(trap(np.exp, 0, 1, n) - ex) for n in (4, 8, 16)]; e2_ = [abs(simp(np.exp, 0, 1, n) - ex) for n in (4, 8, 16)]
c.true('D4 python block ratios', 3.9 < e_[0] / e_[1] < 4.1 and 15 < e2_[0] / e2_[1] < 17)
# practice
c.close('D4 A1', (trap(lambda t: t ** 2, 1, 3, 4), 26 / 3, trap(lambda t: t ** 2, 1, 3, 4) - 26 / 3, 2 * 0.25 * 2 / 12), (8.75, 8.6667, 1 / 12, 1 / 12), 1e-4)
fp = lambda t: 4 / (1 + t * t)
c.close('D4 A2 values', fp(np.array([0, .25, .5, .75, 1.0])), [4, 3.764706, 3.2, 2.56, 2], 1e-6)
c.close('D4 A2', (simp(fp, 0, 1, 4), 37.698824 / 12, math.pi - simp(fp, 0, 1, 4)), (3.141569, 3.141569, 2.4e-5), 2e-6)
c.close('D4 B1', (1e-4 * 12 / math.e, math.sqrt(1e-4 * 12 / math.e), 1e-4 * 180 / math.e, (1e-4 * 180 / math.e) ** .25), (4.41e-4, 0.0210, 6.62e-3, 0.285), 1e-3)
Tc = 0.5 * (1 + math.e); Mc = math.exp(0.5)
c.close('D4 C1', (Tc, Mc, (Tc + 2 * Mc) / 3, ex - (Tc + 2 * Mc) / 3, simp(np.exp, 0, 1, 2)), (1.859141, 1.648721, 1.718861, -5.8e-4, 1.718861), 1e-6)
A_, B_, FA, FB, FM = sp.symbols('A_ B_ FA FB FM')
c.exact('D4 C1 algebra', sp.simplify(((B_ - A_) / 2 * (FA + FB) + 2 * (B_ - A_) * FM) / 3 - (B_ - A_) / 6 * (FA + 4 * FM + FB)), 0)
c.close('D4 D1', (0.25 / 3 * 10, 0.25 / 3 * 12, sum([1, 4, 2, 4, 1]), sum([1, 2, 4, 2, 1])), (0.8333, 1.0, 12, 10), 1e-4)
gq = lambda t: np.exp(-t * t)
c.close('D4 E1 values', gq(np.array([0, .25, .5, .75, 1.0])), [1, 0.939413, 0.778801, 0.569783, 0.367879], 1e-6)
c.close('D4 E1', (simp(gq, 0, 1, 4), simp(gq, 0, 1, 4) - 0.746824), (0.746855, 3.1e-5), 1e-6)
c.close('D4 self-test 2', 3.2e-3 / 2.0e-4, 16)
rgt = lambda f, a, b, n: (b - a) / n * f(a + (b - a) / n * (np.arange(n) + 1)).sum()
c.true('D4 go-further: right rule error is opposite in sign, similar in size', (ex - rgt(np.exp, 0, 1, 16)) < 0 < (ex - lft(np.exp, 0, 1, 16)) and abs(abs(ex - rgt(np.exp, 0, 1, 16)) / abs(ex - lft(np.exp, 0, 1, 16)) - 1) < 0.05)
c.close('D4 go-further: midpoint on x^2 error is -h^2/24 f\'\'', mid(lambda t: t ** 2, 0, 1, 4) - 1 / 3, -(1 / 4) ** 2 / 24 * 2, 1e-12)

# formal layer (Definition 4.21, Proposition 4.22, Theorem 4.23, Proposition 4.24, Theorem 4.25, Proposition 4.26)
c.exact('D4 Prop 4.22 alpha', sol[al], (f2 - f0) / (2 * hs))
c.exact('D4 Prop 4.22 midpoint exact for lines', sp.integrate(sp.Symbol('cc') + sp.Symbol('dd') * x, (x, -hs / 2, hs / 2)), hs * sp.Symbol('cc'))
xi_ = sp.Symbol('xi_')
c.exact('D4 Prop 4.24 integral of (x-xi)^2/2 over a panel', sp.integrate((x - xi_) ** 2 / 2, (x, xi_ - hs / 2, xi_ + hs / 2)), hs ** 3 / 24)
c.exact('D4 Thm 4.25(i) constants', sp.Matrix([R(1, 24) * R(2, 5), R(1, 3) * 2 * R(1, 24), R(1, 60) + R(1, 36), R(1, 2) * R(2, 45)]), sp.Matrix([R(1, 60), R(1, 36), R(2, 45), R(1, 45)]))
c.exact('D4 Thm 4.25 proven constant is four times the sharp one', R(1, 45) / R(1, 180), 4)
c.exact('D4 go-further: int x^2(x^2-h^2)/24 = -h^5/90', sp.integrate(x ** 2 * (x ** 2 - hs ** 2) / 24, (x, -hs, hs)), -hs ** 5 / 90)
c.true('D4 Thm 4.25(i) bound holds for e^x on [0,1]', all(abs(simp(np.exp, 0, 1, n) - ex) <= math.e * (1 / n) ** 4 / 45 for n in (2, 4, 8, 16)))
c.true('D4 Thm 4.23 bound holds for e^x on [0,1]', all(abs(trap(np.exp, 0, 1, n) - ex) <= math.e * (1 / n) ** 2 / 12 for n in (2, 4, 8, 16)))
c.true('D4 Prop 4.24 left bound holds for e^x on [0,1]', all(abs(lft(np.exp, 0, 1, n) - ex) <= math.e * (1 / n) / 2 for n in (2, 4, 8, 16)))
c.true('D4 Prop 4.24 midpoint error in the range of (b-a)h^2/24 f\'\'', all((1 / n) ** 2 / 24 <= ex - mid(np.exp, 0, 1, n) <= math.e * (1 / n) ** 2 / 24 for n in (2, 4, 8, 16)))
hP = (1e-4 * 45 / math.e) ** 0.25
c.close('D4 ex2 proven constant', (hP, 1 / hP), (0.2017, 4.96), 1e-3)
c.true('D4 ex2 proven constant asks for n=6', math.e / 45 * (1 / 6) ** 4 <= 1e-4 < math.e / 45 * (1 / 4) ** 4)
c.close('D4 T_2n = (T_n + M_n)/2', (trap(np.exp, 0, 1, 8), trap(np.sin, 0, np.pi, 4)), ((trap(np.exp, 0, 1, 4) + mid(np.exp, 0, 1, 4)) / 2, (trap(np.sin, 0, np.pi, 2) + mid(np.sin, 0, np.pi, 2)) / 2), 1e-12)
c.close('D4 S_2n = (T_n + 2M_n)/3', simp(np.exp, 0, 1, 8), (trap(np.exp, 0, 1, 4) + 2 * mid(np.exp, 0, 1, 4)) / 3, 1e-12)
c.close('D4 Prop 4.26 trapezoid E/h^2 tends to -(f\'(b)-f\'(a))/12', (ex - trap(np.exp, 0, 1, 256)) * 256 ** 2, -(math.e - 1) / 12, 1e-5)

# Section 8: one PID step
kp, ki, kd, h_pid = sp.Integer(2), sp.Integer(1), sp.Rational(1, 2), sp.Rational(1, 10)
e_pid = [sp.Integer(1), sp.Rational(4, 5), sp.Rational(1, 2)]
T_pid = h_pid / 2 * (e_pid[0] + 2 * e_pid[1] + e_pid[2])
slope_pid = (e_pid[2] - e_pid[1]) / h_pid
c.exact('D4 PID proportional term', kp * e_pid[2], sp.Integer(1))
c.exact('D4 PID trapezoid integral', T_pid, sp.Rational(155, 1000))
c.exact('D4 PID difference quotient', slope_pid, sp.Integer(-3))
c.exact('D4 PID derivative term', kd * slope_pid, sp.Rational(-3, 2))
c.exact('D4 PID command', kp * e_pid[2] + ki * T_pid + kd * slope_pid, sp.Rational(-345, 1000))

# ==== Day 5 (lesson writer) ====
# ---- Section 2: formats, the toy system, epsilon and u
from fractions import Fraction as Fr
from decimal import Decimal
U, EPS = 2.0 ** -53, 2.0 ** -52
toy = sorted((1 + k * Fr(1, 4)) * Fr(2) ** e for e in range(-1, 3) for k in range(4))
c.exact('D5 toy system numbers', sp.Matrix(toy), sp.Matrix([R(1, 2), R(5, 8), R(3, 4), R(7, 8), 1, R(5, 4), R(3, 2), R(7, 4), 2, R(5, 2), 3, R(7, 2), 4, 5, 6, 7]))
c.exact('D5 toy significands', sp.Matrix([1 + k * R(1, 4) for k in range(4)]), sp.Matrix([1, R(5, 4), R(3, 2), R(7, 4)]))
c.exact('D5 toy epsilon, u, largest', sp.Matrix([R(2) ** (1 - 3), R(2) ** -3, (2 - R(1, 4)) * 4]), sp.Matrix([R(1, 4), R(1, 8), 7]))
fmt = {np.float16: (11, -14, 15, 16, 5, 10, (6.5504, 4), (6.10, -5)), np.float32: (24, -126, 127, 32, 8, 23, (3.40, 38), (1.18, -38)), np.float64: (53, -1022, 1023, 64, 11, 52, (1.80, 308), (2.23, -308))}
for tp, (p_, emn, emx, bits, eb, fb, mx, mn) in fmt.items():
    fi = np.finfo(tp)
    c.true('D5 %s precision and exponents' % tp.__name__, fi.nmant + 1 == p_ and fi.minexp == emn and fi.maxexp - 1 == emx and fi.bits == bits and 1 + eb + fb == bits and fi.nmant == fb and fi.nexp == eb)
    c.close('D5 %s largest' % tp.__name__, float(fi.max) / 10.0 ** mx[1], mx[0], 3e-3)
    c.close('D5 %s smallest normalised' % tp.__name__, float(fi.tiny) / 10.0 ** mn[1], mn[0], 3e-3)
    c.close('D5 %s largest = (2-eps)2^emax' % tp.__name__, float(fi.max), (2 - 2.0 ** (1 - p_)) * 2.0 ** emx, 1e-15)
    c.close('D5 %s eps = 2^(1-p)' % tp.__name__, float(fi.eps), 2.0 ** (1 - p_), 1e-15)
c.true('D5 half largest is exactly 65504', float(np.finfo(np.float16).max) == 65504.0 == (2 - 2.0 ** -10) * 2 ** 15)
c.true('D5 2048 exponent patterns, 2046 exponents', 2 ** 11 == 2048 and len(range(-1022, 1024)) == 2046)
c.close('D5 single eps and u', (2.0 ** -23, 2.0 ** -24), (1.19e-7, 5.96e-8), 1e-9)
c.close('D5 double eps and u', (EPS, U), (2.22e-16, 1.11e-16), 1e-18)
c.true('D5 next double after 1 is 1 + eps', np.nextafter(1.0, 2.0) - 1.0 == EPS)
# ---- Section 3: spacing
c.true('D5 Prop 4.29: spacing in [2^e, 2^(e+1)) is eps 2^e', all(np.spacing(2.0 ** e) == EPS * 2.0 ** e and np.spacing(2.0 ** e * 1.7) == EPS * 2.0 ** e for e in range(-20, 60)))
xs5 = np.linspace(1, 33, 4001)
c.true('D5 Prop 4.29: u|x| < spacing <= eps|x|', bool(np.all((U * xs5 < np.spacing(xs5)) & (np.spacing(xs5) <= EPS * xs5))))
c.true('D5 toy: 4 numbers per binade, gaps 1/8, 1/4, 1/2, 1', [toy[i + 1] - toy[i] for i in (0, 4, 8, 12)] == [Fr(1, 8), Fr(1, 4), Fr(1, 2), Fr(1)])
c.true('D5 1e6 lies between 2^19 and 2^20', 2 ** 19 < 1e6 < 2 ** 20)
c.close('D5 spacing near 1e6', (np.spacing(1e6), 2.0 ** 19 * EPS, 2.0 ** -33), (1.16e-10, 2.0 ** -33, 1.16e-10), 1e-12)
c.true('D5 2^53+1 is not a double, spacing 2 there', float(2 ** 53 + 1) != 2 ** 53 + 1 and np.spacing(2.0 ** 53) == 2.0 and 2 ** 53 + 1 == 9007199254740993)
# ---- Section 4: representable fractions, fl(0.1)
c.true('D5 Prop 4.30: denominators of 1/10, 1/5, 1/3 are not powers of 2', all(Fr(q).denominator & (Fr(q).denominator - 1) != 0 for q in (Fr(1, 10), Fr(1, 5), Fr(1, 3))))
c.true('D5 fl(0.1) = 3602879701896397 / 2^55', Fr(0.1) == Fr(3602879701896397, 2 ** 55) and 2 ** 55 == 36028797018963968)
c.true('D5 fl(0.1) decimal digits', str(Decimal(0.1)).startswith('0.1000000000000000055511151231257827'))
c.close('D5 fl(0.1) - 0.1', float(Fr(0.1) - Fr(1, 10)), 5.55e-18, 1e-20)
c.close('D5 relative error of fl(0.1) is about u/2', (float((Fr(0.1) - Fr(1, 10)) / Fr(1, 10)), float((Fr(0.1) - Fr(1, 10)) / Fr(1, 10)) / U), (5.55e-17, 0.5), 1e-3)
# ---- Section 5: rounding examples
def fl_toy(v):
    v = Fr(v); best = min(toy, key=lambda q: (abs(q - v), 0))
    ties = [q for q in toy if abs(q - v) == abs(best - v)]
    if len(ties) == 1: return ties[0]
    def lastbit(q):
        e = 0
        while q / Fr(2) ** e >= 2: e += 1
        while q / Fr(2) ** e < 1: e -= 1
        return int((q / Fr(2) ** e - 1) * 4) % 2
    return [q for q in ties if lastbit(q) == 0][0]
c.true('D5 toy rounding: fl(1.3)=1.25, fl(1.125)=1, fl(1.375)=1.5', fl_toy(Fr(13, 10)) == Fr(5, 4) and fl_toy(Fr(9, 8)) == 1 and fl_toy(Fr(11, 8)) == Fr(3, 2))
c.true('D5 1 + 3u rounds to 1 + 2 eps', 1 + 3 * U == 1 + 2 * EPS and 1 + 2 * EPS != 1 + EPS)
c.true('D5 Thm 4.32: |fl(x)-x| <= u|x| on a sample', all(abs(Fr(float(Fr(k, 997))) - Fr(k, 997)) <= Fr(U) * Fr(k, 997) for k in range(1, 3000)))
# worked example 1: 0.1 + 0.2
s_ex = Fr(0.1) + Fr(0.2)
c.true('D5 ex1 stored inputs', Fr(0.2) == Fr(3602879701896397, 2 ** 54) and Fr(0.1) > Fr(1, 10) and Fr(0.2) > Fr(2, 10))
c.true('D5 ex1 exact sum, odd numerator, in [1/4, 1/2)', s_ex == Fr(10808639105689191, 2 ** 55) and 10808639105689191 % 2 == 1 and Fr(1, 4) <= s_ex < Fr(1, 2) and np.spacing(0.3) == 2.0 ** -54)
c.true('D5 ex1 halfway and ties to even', s_ex == Fr(5404319552844595 + 5404319552844596, 2 * 2 ** 54) and Fr(0.1 + 0.2) == Fr(5404319552844596, 2 ** 54) and 5404319552844596 % 2 == 0)
c.true('D5 ex1 fl(0.3) and the computed sum', Fr(0.3) == Fr(5404319552844595, 2 ** 54) and Fr(0.3) < Fr(3, 10) and str(Decimal(0.1 + 0.2)).startswith('0.3000000000000000444') and (0.1 + 0.2) - 0.3 == 2.0 ** -54)
c.close('D5 ex1 one spacing', 2.0 ** -54, 5.55e-17, 1e-19)
c.true('D5 ex1 0.1 + 0.2 == 0.3 is false', (0.1 + 0.2 == 0.3) is False)
# ---- Section 6: cancellation
c.close('D5 kappa for 3 and 1', (3 + 1) / (3 - 1), 2)
aa, bb = 1.0, 1.0 + 1e-4
c.close('D5 kappa for numbers agreeing in k digits is about 2 10^k', (aa + bb) / abs(aa - bb), 2e4, 1e-3)
x6 = 1e-6
naive6, stable6 = 1 - math.cos(x6), 2 * math.sin(x6 / 2) ** 2
true6 = float(sp.N(1 - sp.cos(sp.Rational(1, 10 ** 6)), 30))
c.close('D5 ex2 bound 2u/x^2', 2 * U / x6 ** 2, 2.2e-4, 3e-6)
c.close('D5 ex2 naive and true', (naive6, true6, stable6), (5.000444502911705e-13, 4.999999999999583e-13, 4.999999999999583e-13), 1e-25)
c.close('D5 ex2 relative error', abs(naive6 - true6) / true6, 8.9e-5, 1e-6)
c.true('D5 ex2 inside the bound', abs(naive6 - true6) / true6 <= 2 * U / x6 ** 2)
c.true('D5 ex2 numpy agrees with math', 1 - np.cos(x6) == naive6 and 2 * np.sin(x6 / 2) ** 2 == stable6)
c.true('D5 figure: naive 1 - cos x is 0 at the smallest x', 1 - math.cos(1e-8) == 0.0)
X15 = 1e15
r1, r0 = math.sqrt(X15 + 1), math.sqrt(X15)
true15 = float(sp.N(sp.sqrt(sp.Integer(10) ** 15 + 1) - sp.sqrt(sp.Integer(10) ** 15), 30))
c.true('D5 ex3 x+1 is exact and the roots are about 3.16e7', X15 + 1 - X15 == 1 and abs(r0 - 3.16e7) < 1e5)
c.true('D5 ex3 roots agree in their first 14 significant digits only', sp.floor(sp.sqrt(sp.Integer(10) ** 15 + 1) * 10 ** 6) == sp.floor(sp.sqrt(sp.Integer(10) ** 15) * 10 ** 6) and sp.floor(sp.sqrt(sp.Integer(10) ** 15 + 1) * 10 ** 7) != sp.floor(sp.sqrt(sp.Integer(10) ** 15) * 10 ** 7) and len(str(sp.floor(sp.sqrt(sp.Integer(10) ** 15) * 10 ** 6))) == 14)
c.close('D5 ex3 kappa about 4x and kappa u', ((r1 + r0) / true15 / (4 * X15), (r1 + r0) / true15 * U), (1.0, 0.44), 6e-3)
c.close('D5 ex3 naive, true, rewritten', (r1 - r0, true15, 1 / (r1 + r0)), (1.862645149230957e-08, 1.5811388300841893e-08, 1.5811388300841893e-08), 1e-22)
c.close('D5 ex3 error 18 percent', abs((r1 - r0) - true15) / true15, 0.18, 3e-3)
# ---- Section 7: forward difference of sin at 1
s1, c1_ = math.sin(1), math.cos(1)
c.close('D5 ex4 sin 1', s1, 0.84, 2e-3)
c.close('D5 ex4 best step and bound', (2 * math.sqrt(U * s1 / s1), 2 * math.sqrt(s1 * U * s1)), (2.1e-8, 1.8e-8), 3e-10)
fdtab = [(math.sin(1 + 10.0 ** -k) - s1) / 10.0 ** -k - c1_ for k in (1, 3, 5, 7, 9, 11, 13)]
rel('D5 ex4 table', fdtab, [-4.29e-2, -4.21e-4, -4.21e-6, -4.18e-8, 5.25e-8, -1.17e-6, -7.34e-4], 0.01)
rel('D5 ex4 truncation term -h sin1/2 for h >= 1e-5', [-0.5 * 10.0 ** -k * s1 for k in (1, 3, 5)], fdtab[:3], 0.03)
c.true('D5 ex4 errors fall by about 100 per step of the table down to 1e-5', 95 < fdtab[0] / fdtab[1] < 105 and 99 < fdtab[1] / fdtab[2] < 101)
c.true('D5 Thm 4.36 bound holds in the table (rho = u|f|, plus the rounding of 1+h)', all(abs(e_) <= 0.5 * h_ * math.sin(1 + h_) + 2 * U * 1.0 / h_ + c1_ * U * 2 / h_ for e_, h_ in zip(fdtab, [10.0 ** -k for k in (1, 3, 5, 7, 9, 11, 13)])))
hb = 2.0 ** -26
c.close('D5 python block: h = 2^-26 and its error', (hb, (np.sin(1 + hb) - np.sin(1)) / hb - np.cos(1)), (1.49e-8, -6.9e-9), 1e-10)
c.true('D5 python block: 1 + 2^-26 is exact', (1 + hb) - 1 == hb)
Am, Bm = sp.symbols('Am Bm', positive=True); hh_ = sp.symbols('hh_', positive=True)
gfun = Am * hh_ + Bm / hh_
c.exact('D5 Thm 4.36 minimiser of Ah + B/h', sp.solve(sp.diff(gfun, hh_), hh_)[0], sp.sqrt(Bm / Am))
c.exact('D5 Thm 4.36 minimum value', sp.simplify(gfun.subs(hh_, sp.sqrt(Bm / Am)) - 2 * sp.sqrt(Am * Bm)), 0)
M2s, rhos = sp.symbols('M2s rhos', positive=True)
c.exact('D5 Thm 4.36 h* and minimum with A = M2/2, B = 2 rho', sp.Matrix([sp.sqrt((2 * rhos) / (M2s / 2)), 2 * sp.sqrt(M2s / 2 * 2 * rhos)]), sp.Matrix([2 * sp.sqrt(rhos / M2s), 2 * sp.sqrt(M2s * rhos)]))
# ---- Section 8: overflow and underflow
c.close('D5 single overflow threshold', math.log(float(np.finfo(np.float32).max)), 88.72, 1e-4)
with np.errstate(over='ignore'):
    c.true('D5 e^88 stored, e^89 overflows in single', np.isfinite(np.exp(np.float32(88))) and np.isinf(np.exp(np.float32(89))))
c.close('D5 e^88 and e^89', (math.exp(88), math.exp(89)), (1.65e38, 4.49e38), 1e-3 * 1e38)
c.close('D5 single underflow threshold', math.log(float(np.finfo(np.float32).tiny)), -87.34, 1e-4)
c.close('D5 2^-126', 2.0 ** -126, 1.18e-38, 1e-40)
c.close('D5 half overflow threshold', math.log(65504), 11.09, 1e-3)
c.exact('D5 Prop 4.37 largest significand 2 - eps (p=24)', sum(R(1, 2 ** j) for j in range(24)), 2 - R(1, 2 ** 23))
# ---- Practice
c.close('D5 A1 eps and u', (2.0 ** -10, 2.0 ** -11), (9.77e-4, 4.88e-4), 1e-6)
c.true('D5 A1 spacings 1 and 2', np.spacing(np.float16(1500)) == 1 and np.spacing(np.float16(3000)) == 2 and 2.0 ** -10 * 2 ** 10 == 1)
c.true('D5 A1 fl(2049)=2048, fl(2051)=2052', float(np.float16(2049)) == 2048 and float(np.float16(2051)) == 2052)
c.true('D5 A1 relative error 1/2049 below u', 1 / 2049 < 2.0 ** -11)
c.true('D5 A2 stored exactly or not', all(Fr(float(q)) == q for q in (Fr(3, 8), Fr(5, 16))) and all(Fr(float(q)) != q for q in (Fr(1, 5), Fr(3, 5), Fr(7, 24))))
c.true('D5 A2 toy rounding of 2.3 and 6.6', fl_toy(Fr(23, 10)) == Fr(5, 2) and fl_toy(Fr(66, 10)) == 7)
c.close('D5 A2 relative errors', (0.2 / 2.3, 0.4 / 6.6), (0.0870, 0.0606), 1e-4)
bq = 1e6; dq = math.sqrt(bq * bq - 4)
rootq = float(sp.nsolve(x ** 2 - 10 ** 6 * x + 1, x, 1e-6, prec=40))
c.close('D5 B1 d and b - d', (dq, bq - dq), (999999.999998, 2e-6), 1e-9)
c.close('D5 B1 kappa and bound', ((bq + dq) / (bq - dq), (bq + dq) / (bq - dq) * U), (1e12, 1.1e-4), 1e-2 * 1e12)
c.close('D5 B1 kappa u', (bq + dq) / (bq - dq) * U, 1.1e-4, 2e-6)
c.close('D5 B1 relative difference of b and d', (bq - dq) / bq, 2e-12, 1e-15)
c.close('D5 B1 naive and root', ((bq - dq) / 2, rootq), (1.00000761449337e-06, 1.000000000001e-06), 1e-20)
c.close('D5 B1 relative error', abs((bq - dq) / 2 - rootq) / rootq, 7.6e-6, 2e-8)
c.close('D5 B1 rewritten formula', 2 / (bq + dq), rootq, 1e-22)
c.exact('D5 B1 b^2 - d^2 = 4', sp.expand(sp.Symbol('b') ** 2 - (sp.Symbol('b') ** 2 - 4)), 4)
hc = (3 * U * s1 / c1_) ** (1 / 3)
c.close('D5 C1 best central step and bound', (hc, c1_ * hc ** 2 / 6 + U * s1 / hc), (8.0e-6, 1.7e-11), 1e-7)
c.close('D5 C1 central bound', c1_ * hc ** 2 / 6 + U * s1 / hc, 1.7e-11, 1e-12)
c.true('D5 C1 about three digits better than the forward difference', 500 < (2 * s1 * math.sqrt(U)) / (c1_ * hc ** 2 / 6 + U * s1 / hc) < 2000)
c.true('D5 C1 central difference at h=1e-5 has error near 1e-11', 5e-12 < abs((math.sin(1 + 1e-5) - math.sin(1 - 1e-5)) / 2e-5 - c1_) < 3e-11)
fp_ = sp.Function('fp_'); xs_, hs_ = sp.symbols('xs_ hs_')
cen = (sp.series(fp_(xs_ + hs_), hs_, 0, 4).removeO() - sp.series(fp_(xs_ - hs_), hs_, 0, 4).removeO()) / (2 * hs_)
c.exact('D5 C1 central difference expansion', sp.simplify(sp.expand(cen.doit()) - sp.diff(fp_(xs_), xs_) - hs_ ** 2 / 6 * sp.diff(fp_(xs_), xs_, 3)), 0)
dd = 1.0001 - 1
c.close('D5 D1 computed difference', dd, 9.999999999998899e-05, 1e-19)
c.close('D5 D1 correct bound and actual', (1.0001e4 * U, abs(dd - 1e-4) / 1e-4, 2 * U), (1.1e-12, 1.1e-13, 2.2e-16), 2e-14)
c.true('D5 D1 actual is about 500 times 2u', 450 < (abs(dd - 1e-4) / 1e-4) / (2 * U) < 550)
c.true('D5 D1 subtraction exact', Fr(dd) == Fr(1.0001) - 1)
with np.errstate(over='ignore'):
    x32, y32 = np.float32(3e20), np.float32(4e20)
    c.true('D5 E1 overflow in single', np.isinf(x32 * x32) and np.isinf(np.sqrt(x32 * x32 + y32 * y32)))
s32 = max(x32, y32)
c.close('D5 E1 scaled', (float((x32 / s32) ** 2), float(s32 * np.sqrt((x32 / s32) ** 2 + (y32 / s32) ** 2))), (0.5625, 5e20), 1e-6)
c.close('D5 E1 9e40 > 3.40e38', (3e20) ** 2, 9e40, 1e-9 * 1e40)
# ---- Why it matters and self-test
c.true('D5 why: half u about 4.9e-4; 1e6 + 0.01 == 1e6 in single, spacing 0.0625', abs(2.0 ** -11 - 4.9e-4) < 1e-5 and np.float32(1e6) + np.float32(0.01) == np.float32(1e6) and np.spacing(np.float32(1e6)) == 0.0625)
c.close('D5 self-test 2: spacing in [1024, 2048)', (np.spacing(1500.0), 2.0 ** -42), (2.27e-13, 2.27e-13), 1e-15)
c.true('D5 self-test 3: 0.75 stored, 0.7 not', Fr(0.75) == Fr(3, 4) and Fr(0.7) != Fr(7, 10))
c.close('D5 self-test 4', (1.001 + 1) / 0.001, 2001, 1e-6)
c.true('D5 self-test 5: fl(3.25) = 3 in the toy system', fl_toy(Fr(13, 4)) == 3)

# ==== Day 6 checkpoint and teaching guide ====
# ---- the card and the warning about the best step
c.close('D6 card: sqrt(eps) and sqrt(u)', (math.sqrt(EPS), math.sqrt(U)), (1.5e-8, 1.1e-8), 1e-9)
c.close('D6 card: the two differ by the factor sqrt 2', math.sqrt(EPS) / math.sqrt(U), math.sqrt(2))
c.close('D6 card: e^x overflows near 710', math.log(float(np.finfo(np.float64).max)), 709.78, 1e-4)
# ---- marking scheme and thresholds (also in the teaching guide)
k6_marks = [4, 6, 6, 4]
c.close('D6 total marks', sum(k6_marks), 20)
c.close('D6 secure marks (three quarters, rounded up)', [math.ceil(0.75 * m) for m in k6_marks], [3, 5, 5, 3])
c.close('D6 half marks', [m / 2 for m in k6_marks], [2, 3, 3, 2])
c.close('D6 pass mark and 3/4 of 6', (0.75 * 20, 0.75 * 6), (15, 4.5))
# ---- (a)
k6_f = sp.sqrt(x)
c.exact('D6 a f(9), f prime(9), f double prime(9)', sp.Matrix([k6_f.subs(x, 9), sp.diff(k6_f, x).subs(x, 9), sp.diff(k6_f, x, 2).subs(x, 9)]), sp.Matrix([3, R(1, 6), -R(1, 108)]))
c.exact('D6 a linear estimate 3.05', 3 + R(1, 6) * R(3, 10), R(61, 20))
c.close('D6 a 3.05 squared', 3.05 ** 2, 9.3025)
c.close('D6 a true value and error', (math.sqrt(9.3), math.sqrt(9.3) - 3.05), (3.049590, -4.1e-4), 1e-6)
k6_curv = -R(1, 108) * R(9, 100) / 2
c.close('D6 a curvature term and quadratic estimate', (float(k6_curv), float(R(61, 20) + k6_curv)), (-4.2e-4, 3.049583), 4e-6)
c.true('D6 a quadratic estimate within 7e-6', abs(math.sqrt(9.3) - float(R(61, 20) + k6_curv)) < 7e-6)
# ---- (b)
c.close('D6 b T2 and nodes', (trap(lambda t: t ** 2, 0, 2, 2), 1 * (0 / 2 + 1 + 4 / 2)), (3, 3))
c.exact('D6 b exact value and I - T2', sp.Matrix([sp.integrate(x ** 2, (x, 0, 2)), sp.integrate(x ** 2, (x, 0, 2)) - 3]), sp.Matrix([R(8, 3), -R(1, 3)]))
c.exact('D6 b formula -(b-a)h^2/12 f\'\'', -R(2 * 1 * 2, 12), -R(1, 3))
c.close('D6 b Simpson would be exact', simp(lambda t: t ** 2, 0, 2, 2), 8 / 3)
c.close('D6 teacher note: end weights 1 give T2 = 5', 1 * (0 + 1 + 4), 5)
# ---- (c)
k6_T3 = sum(0.5 ** j / math.factorial(j) for j in range(4))
k6_bound = math.exp(0.5) * 0.5 ** 4 / 24
c.close('D6 c M, bound, cubic, value', (math.exp(0.5), 1.6487 * 0.0625 / 24, k6_bound, k6_T3, math.exp(0.5)), (1.6487, 0.0043, 0.0043, 1.645833, 1.648721), 1e-4)
c.close('D6 c actual error', math.exp(0.5) - k6_T3, 0.0029, 5e-5)
c.close('D6 c six decimals', (k6_T3, math.exp(0.5)), (1.645833, 1.648721), 1e-6)
c.true('D6 c bound holds, M = 1 gives 0.0026 which is not a bound', math.exp(0.5) - k6_T3 <= k6_bound and abs(0.5 ** 4 / 24 - 0.0026) < 5e-5 and 0.5 ** 4 / 24 < math.exp(0.5) - k6_T3)
c.true('D6 c error is increasing on [0, 0.5], so x = 0.5 is the worst point', bool(np.all(np.diff([math.exp(t) - sum(t ** j / math.factorial(j) for j in range(4)) for t in np.linspace(0, 0.5, 51)]) > 0)))
c.close('D6 teacher note: n in place of n+1', math.exp(0.5) * 0.5 ** 3 / 6, 0.034, 5e-4)
# ---- (d)
c.true('D6 d 1 + 2^-53 == 1', 1 + 2.0 ** -53 == 1.0 and np.float64(1) + np.float64(2) ** -53 == 1)
c.true('D6 d halfway between 1 and 1 + eps', Fr(1) + Fr(1, 2 ** 53) == (Fr(1) + Fr(1.0 + EPS)) / 2 and np.nextafter(1.0, 2.0) == 1.0 + EPS)
c.true('D6 d 1 - 2^-53 is stored exactly and differs from 1', Fr(1.0 - 2.0 ** -53) == 1 - Fr(1, 2 ** 53) and 1.0 - 2.0 ** -53 != 1.0)
c.true('D6 d repair example 1 + 3u rounds to 1 + 2 eps = 1 + 2^-51', 1 + 3 * 2.0 ** -53 == 1.0 + 2.0 ** -51)
c.true('D6 teacher note: 1 + (2^-53 + 2^-105) rounds up to 1 + eps', Fr(2.0 ** -53 + 2.0 ** -105) == Fr(1, 2 ** 53) + Fr(1, 2 ** 105) and 1.0 + (2.0 ** -53 + 2.0 ** -105) == 1.0 + EPS)
# ---- bridge problem
k6_t = sp.symbols('k6_t', real=True)
k6_q = sp.expand(sum((sp.I * k6_t) ** j / sp.factorial(j) for j in range(5)))
c.exact('D6 bridge real and imaginary parts', sp.Matrix([sp.re(k6_q), sp.im(k6_q)]), sp.Matrix([1 - k6_t ** 2 / 2 + k6_t ** 4 / 24, k6_t - k6_t ** 3 / 6]))
k6_re, k6_im = 1 - 0.6 ** 2 / 2 + 0.6 ** 4 / 24, 0.6 - 0.6 ** 3 / 6
c.close('D6 bridge q(0.6) and modulus', (k6_re, k6_im, math.hypot(k6_re, k6_im)), (0.8254, 0.564, 0.999691), 1e-6)
rel('D6 bridge bounds of the two parts', (0.6 ** 6 / math.factorial(6), 0.6 ** 5 / math.factorial(5)), (6.48e-5, 6.48e-4), 2e-3)
k6_dist_bound = math.hypot(0.6 ** 6 / 720, 0.6 ** 5 / 120)
rel('D6 bridge distance bound', k6_dist_bound, 6.51e-4, 2e-3)
c.close('D6 bridge cos 0.6 and sin 0.6', (math.cos(0.6), math.sin(0.6)), (0.825336, 0.564642), 1e-6)
rel('D6 bridge sizes of the two errors', (abs(k6_re - math.cos(0.6)), abs(k6_im - math.sin(0.6))), (6.4e-5, 6.4e-4), 0.01)
k6_dist = abs(complex(k6_re, k6_im) - complex(math.cos(0.6), math.sin(0.6)))
rel('D6 bridge actual distance', k6_dist, 6.46e-4, 1e-3)
c.true('D6 bridge each part within its bound, distance within the bound', abs(k6_re - math.cos(0.6)) <= 0.6 ** 6 / 720 and abs(k6_im - math.sin(0.6)) <= 0.6 ** 5 / 120 and k6_dist <= k6_dist_bound)
# 0.6 in binary: 3/5 = 0.1001 1001 ... (block 1001), then half precision
c.exact('D6 bridge 0.100110011001..._2 = 3/5', R(9, 16) / (1 - R(1, 16)), R(3, 5))
k6_bits = ''
k6_r = Fr(3, 5)
for _ in range(20):
    k6_r *= 2
    k6_bits += str(int(k6_r >= 1))
    k6_r -= int(k6_r >= 1)
c.true('D6 bridge binary digits of 0.6', k6_bits == '10011001100110011001')
c.true('D6 bridge ten bits after the point, discarded tail more than half', k6_bits[1:11] == '0011001100' and k6_bits[11:15] == '1100')
k6_h = Fr(int('10011001101', 2), 2 ** 11)
c.true('D6 bridge fl(0.6) = 1229/2048 = 0.60009765625', k6_h == Fr(1229, 2048) == Fr(float(np.float16(0.6))) and float(k6_h) == 0.60009765625)
c.true('D6 bridge d = 1/10240 and delta = 1/6144', k6_h - Fr(3, 5) == Fr(1, 10240) and (k6_h - Fr(3, 5)) / Fr(3, 5) == Fr(1, 6144))
rel('D6 bridge d, delta, u', (1 / 10240, 1 / 6144, 2.0 ** -11), (9.8e-5, 1.6e-4, 4.9e-4), 0.02)
k6_moved = abs(complex(math.cos(float(k6_h)), math.sin(float(k6_h))) - complex(math.cos(0.6), math.sin(0.6)))
rel('D6 bridge e^(ix) moves by about |d|', k6_moved, 1 / 10240, 1e-3)
rel('D6 bridge truncation about 6.6 times the input error', k6_dist / (1 / 10240), 6.6, 0.01)
c.close('D6 bridge p bound', math.log(1 / 6.51e-4) / math.log(2), 10.6, 0.05)
c.true('D6 bridge smallest p is 11', 2.0 ** -11 < k6_dist_bound <= 2.0 ** -10)
c.true('D6 bridge double u is more than 1e12 times smaller than the bound', k6_dist_bound / U > 1e12)
# ---- cumulative review
c.exact('D6 R1 sum of 4^-k', sp.summation(R(1, 4) ** sp.Symbol('k6_k', integer=True), (sp.Symbol('k6_k', integer=True), 1, sp.oo)), R(1, 3))
c.exact('D6 R2 (1+i)^10', sp.expand((1 + sp.I) ** 10), 32 * sp.I)
c.close('D6 R3 halvings', 8 * math.log(10) / math.log(2), 26.58, 5e-3)
c.true('D6 R3 n = 27 is the first', 2.0 ** -27 < 1e-8 <= 2.0 ** -26)
c.close('D6 R3 h', 2.0 ** -27, 7.5e-9, 1e-10)
k6_A = sp.Matrix([[1, -1, 1], [1, 0, 0], [1, 1, 1]])
k6_c = k6_A.LUsolve(sp.Matrix([1, 2, 7]))
c.exact('D6 R4 coefficients', k6_c, sp.Matrix([2, 3, 2]))
c.exact('D6 R4 integral and Simpson', sp.Matrix([sp.integrate(k6_c[0] + k6_c[1] * x + k6_c[2] * x ** 2, (x, -1, 1)), R(1, 3) * (1 + 4 * 2 + 7)]), sp.Matrix([R(16, 3), R(16, 3)]))
k6_M = np.array([[1, -1], [1, 0], [1, 1]], dtype=float)
k6_y = np.exp(np.array([-1.0, 0.0, 1.0]))
k6_fit = np.linalg.solve(k6_M.T @ k6_M, k6_M.T @ k6_y)
c.close('D6 R5 A^T A', k6_M.T @ k6_M, [[3, 0], [0, 2]])
c.close('D6 R5 C and D', k6_fit, [(1 + math.e + 1 / math.e) / 3, (math.e - 1 / math.e) / 2])
c.close('D6 R5 C and D to three decimals', k6_fit, [1.362, 1.175], 5e-4)
k6_res = k6_y - k6_M @ k6_fit
c.close('D6 R5 residuals and sum of squares', list(k6_res) + [k6_res @ k6_res], [0.181, -0.362, 0.181, 0.197], 5e-4)
c.close('D6 R5 residuals sum to zero', k6_res.sum(), 0)
k6_tan = k6_y - k6_M @ np.array([1.0, 1.0])
c.close('D6 R5 tangent errors and sum of squares', list(k6_tan) + [k6_tan @ k6_tan], [0.368, 0, 0.718, 0.651], 5e-4)
c.close('D6 R6 bits', (math.log2(1e4), 24 - math.log2(1e4), (24 - math.log2(1e4)) * math.log10(2)), (13.3, 10.7, 3.2), 0.05)

# ---- teaching guide
c.exact('TG prereq 1', sp.Matrix([sp.diff(x ** 5, x), sp.diff(sp.exp(3 * x), x), sp.diff(sp.sin(2 * x), x)]), sp.Matrix([5 * x ** 4, 3 * sp.exp(3 * x), 2 * sp.cos(2 * x)]))
c.exact('TG prereq 2', sp.integrate(3 * x ** 2, (x, 1, 2)), 7)
c.true('TG prereq 3', 2 ** 10 == 1024 and abs(math.log(10) / math.log(2) - 3.32) < 5e-3)
c.true('TG prereq 4', int('101', 2) / 8 == 0.625 and int('1101', 2) == 13 == 8 + 4 + 1)
c.exact('TG prereq 5', sp.Matrix([sp.I ** 3, sp.I ** 4, sp.exp(sp.I * sp.pi)]), sp.Matrix([-sp.I, 1, -1]))
c.true('TG video 53:41, of which the first 40 to 45 minutes', 40 * 60 < 45 * 60 < 53 * 60 + 41)
k6_plans = {1: [(0, 8), (8, 13), (13, 60), (60, 75), (75, 100), (100, 120), (120, 150), (150, 170), (170, 180)],
            2: [(0, 8), (8, 60), (60, 75), (75, 105), (105, 120), (120, 155), (155, 170), (170, 180)],
            3: [(0, 8), (8, 55), (55, 60), (60, 95), (95, 120), (120, 155), (155, 170), (170, 180)],
            4: [(0, 8), (8, 60), (60, 75), (75, 100), (100, 120), (120, 155), (155, 170), (170, 180)],
            5: [(0, 8), (8, 53), (53, 60), (60, 90), (90, 120), (120, 155), (155, 170), (170, 180)],
            6: [(0, 5), (5, 60), (60, 80), (80, 95), (95, 120), (120, 160), (160, 180)]}
for k6_d, k6_s in k6_plans.items():
    c.true('TG day %d plan runs from 0 to 180 without gaps' % k6_d, k6_s[0][0] == 0 and k6_s[-1][1] == 180 and all(k6_s[i][1] == k6_s[i + 1][0] for i in range(len(k6_s) - 1)))
c.close('TG day 6 task takes about 75 minutes', 80 - 5, 75)
c.close('TG D1 exit ticket', (1 + 10 * 0.02, 1 + 10 * 0.02 + 45 * 0.02 ** 2, 1.02 ** 10), (1.2, 1.218, 1.218994), 1e-6)
c.close('TG D1 board numbers', (2 + 0.3 / 12, 2 + 0.3 / 12 - 0.3 ** 2 / 288, 0.3 * 0.2), (2.025, 2.0246875, 0.06))
c.close('TG D2 exit ticket', (1 - 0.1 + 0.1 ** 2 / 2, math.exp(-0.1)), (0.905, 0.904837), 1e-6)
c.close('TG D3 exit ticket', (0.3 ** 4 / 24, math.cos(0.3) - (1 - 0.3 ** 2 / 2)), (3.375e-4, 3.365e-4), 1e-7)
c.exact('TG D4 exit ticket', sp.Matrix([R(1, 6) * (0 + 4 * R(1, 16) + 1), sp.integrate(x ** 4, (x, 0, 1)), R(1, 5) - R(5, 24)]), sp.Matrix([R(5, 24), R(1, 5), -R(1, 120)]))
c.close('TG D5 exit ticket spacing', (np.spacing(8.0), np.spacing(15.9), 2.0 ** -49), (2.0 ** -49, 2.0 ** -49, 1.78e-15), 5e-18)
c.true('TG D5 exit ticket fl(2.2) = 2 in the toy system', fl_toy(Fr(11, 5)) == 2)
c.close('TG D5 exit ticket delta', (2 - 2.2) / 2.2, -0.091, 5e-4)
c.close('TG discussion Q5: ratio 16, order 4', (4e-3 / 2.5e-4, math.log2(4e-3 / 2.5e-4)), (16, 4))

# ==== Reference sheet and computational lab ====
import os as rl_os, re as rl_re, subprocess as rl_sp, sys as rl_sys
from _check import same_output as rl_same

rl_week = rl_os.path.join(rl_os.path.dirname(rl_os.path.abspath(__file__)), '..', '..', 'docs', 'weeks', 'week-04-single-variable-calculus-and-numerical-error')
rl_read = lambda name: open(rl_os.path.join(rl_week, name), encoding='utf8').read()
# the reference sheet lists exactly items 4.1 to 4.37, with the kinds used on the day pages
rl_pages = [p for p in sorted(rl_os.listdir(rl_week)) if rl_re.match(r'day-[1-5]-', p)]
rl_days = {}
for rl_d, rl_p in enumerate(rl_pages, 1):
    for rl_kind, rl_num in rl_re.findall(r'^> \*\*(Definition|Theorem|Proposition|Lemma|Corollary) 4\.(\d+) ', rl_read(rl_p), flags=rl_re.M):
        rl_days[int(rl_num)] = (rl_kind, rl_d)
rl_ref = rl_read('reference.md')
rl_listed = {int(n): (k, int(d)) for k, n, d in rl_re.findall(r'^- \*\*(Definition|Theorem|Proposition|Lemma|Corollary) 4\.(\d+) \(.*?\)\*\*, Day (\d)', rl_ref, flags=rl_re.M)}
c.true('REF five day pages found', len(rl_pages) == 5)
c.true('REF day pages number their items 4.1 to 4.37', sorted(rl_days) == list(range(1, 38)))
c.true('REF reference sheet matches kind and day of every item', rl_listed == rl_days)
# names in the reference sheet are the names on the day pages (mathematics marks ignored)
rl_plain = lambda s: rl_re.sub(r'[$\\^{}]', '', s)
rl_names_day = {}
for rl_p in rl_pages:
    for rl_num, rl_name in rl_re.findall(r'^> \*\*(?:Definition|Theorem|Proposition|Lemma|Corollary) 4\.(\d+) \((.*?)\)\.\*\*', rl_read(rl_p), flags=rl_re.M):
        rl_names_day[int(rl_num)] = rl_plain(rl_name)
rl_names_ref = {int(n): rl_plain(m) for n, m in rl_re.findall(r'^- \*\*(?:Definition|Theorem|Proposition|Lemma|Corollary) 4\.(\d+) \((.*?)\)\*\*', rl_ref, flags=rl_re.M)}
c.true('REF names agree with the day pages', rl_names_ref == rl_names_day)
# format table and formulas
# (mantissa, power of ten) pairs, because 1.80e308 itself is not a double
for rl_tp, rl_p_, rl_u, rl_mx, rl_mn in ((np.float16, 11, (4.88, -4), (6.5504, 4), (6.10, -5)), (np.float32, 24, (5.96, -8), (3.40, 38), (1.18, -38)),
                                         (np.float64, 53, (1.11, -16), (1.80, 308), (2.23, -308))):
    rl_fi = np.finfo(rl_tp)
    c.true('REF format %s precision' % rl_tp.__name__, rl_fi.nmant + 1 == rl_p_)
    c.close('REF format %s u' % rl_tp.__name__, 2.0 ** -rl_p_ / 10.0 ** rl_u[1], rl_u[0], 2e-3)
    c.close('REF format %s largest' % rl_tp.__name__, float(rl_fi.max) / 10.0 ** rl_mx[1], rl_mx[0], 2e-3)
    c.close('REF format %s smallest normalised' % rl_tp.__name__, float(rl_fi.tiny) / 10.0 ** rl_mn[1], rl_mn[0], 4e-3)
rl_a, rl_b, rl_d_ = sp.symbols('rl_a rl_b rl_d_', positive=True)
c.exact('REF rewrite (b-d)/2 = (b^2-d^2)/(2(b+d))', sp.simplify((rl_b - rl_d_) / 2 - (rl_b ** 2 - rl_d_ ** 2) / (2 * (rl_b + rl_d_))), 0)
c.exact('REF rewrite sqrt(x+1)-sqrt(x)', sp.simplify((sp.sqrt(rl_a + 1) - sp.sqrt(rl_a)) * (sp.sqrt(rl_a + 1) + sp.sqrt(rl_a))), 1)
c.exact('REF rewrite 1 - cos x', sp.simplify(1 - sp.cos(x) - 2 * sp.sin(x / 2) ** 2), 0)
c.exact('REF tanh derivative', sp.simplify(sp.diff(sp.tanh(x), x) - 1 + sp.tanh(x) ** 2), 0)
c.close('REF best step of order 1e-8: sqrt u, sqrt eps', (math.sqrt(U), math.sqrt(EPS)), (1.1e-8, 1.5e-8), 1e-9)
c.true('REF toy rounding 1.125 goes down', fl_toy(Fr(9, 8)) == 1)

# lab.md: run every lab and compare its output with the Expected output block
rl_lab = rl_read('lab.md')
rl_codes = rl_re.findall(r'```python\n(.*?)```', rl_lab, flags=rl_re.S)
rl_wants = rl_re.findall(r'<summary>Expected output</summary>\s*```text\n(.*?)```', rl_lab, flags=rl_re.S)
c.true('LAB six labs with code and expected output', len(rl_codes) == 6 and len(rl_wants) == 6)
rl_outs = []
for rl_k, (rl_code, rl_want) in enumerate(zip(rl_codes, rl_wants), 1):
    rl_got = rl_sp.run([rl_sys.executable, '-c', rl_code], capture_output=True, text=True, timeout=60, cwd='/tmp').stdout
    rl_outs.append(rl_got)
    c.true('LAB %d output matches the Expected output block' % rl_k, rl_same(rl_got, rl_want, loose=rl_k in (2, 3))[0])
# Lab 1: halving stops at 2^(1-p); spacing / (u x) in (1, 2]; ties at 1e16
c.true('LAB1 exponents -10 and -23', '2^-10' in rl_outs[0] and '2^-23' in rl_outs[0])
rl_ratio = [float(np.spacing(v)) / v / U for v in (1.0, 1000.0, 1e9, 1e16)]
c.close('LAB1 ratios', rl_ratio, [2.000, 1.024, 1.074, 1.801], 5e-4)
c.true('LAB1 ratios in (1, 2]', all(1 < r_ <= 2 for r_ in rl_ratio))
c.true('LAB1 ties at 1e16: +1 is lost, +3 gives 4', 1e16 + 1.0 == 1e16 and (1e16 + 3.0) - 1e16 == 4.0 and np.spacing(1e16) == 2)
# Lab 2: every step stays under the bound, rows fall by about 64, best step next to h*
rl_M2, rl_rho = 0.25 * 2.0 ** -1.5, U * math.sqrt(2.0)
rl_E = {j: abs((np.sqrt(2.0 + 2.0 ** -j) - np.sqrt(2.0)) / 2.0 ** -j - 1.0 / (2.0 * np.sqrt(2.0))) for j in range(2, 51)}
c.true('LAB2 measured errors never exceed the bound of Theorem 4.36', all(rl_E[j] <= (rl_M2 * 2.0 ** -j / 2 + 2 * rl_rho / 2.0 ** -j) * (1 + 1e-6) for j in rl_E))
c.true('LAB2 error falls by about 64 per row above the best step', all(58 < rl_E[j] / rl_E[j + 6] < 70 for j in (4, 10, 16)))
c.true('LAB2 best step is 2^-23 with error about 6.1e-9', min(rl_E, key=rl_E.get) == 23 and abs(rl_E[23] - 6.1e-9) < 1e-10)
c.close('LAB2 h* = 8 sqrt(u) = 8.4e-8', (2 * math.sqrt(rl_rho / rl_M2), 8 * math.sqrt(U), 2.0 ** -23), (8.4e-8, 8.4e-8, 1.2e-7), 2e-9)
c.close('LAB2 h* over sqrt u is 8', 2 * math.sqrt(rl_rho / rl_M2) / math.sqrt(U), 8)
c.true('LAB2 about eight correct digits', 7 < -math.log10(rl_E[23] * 2 * math.sqrt(2.0)) < 8.5)
# Lab 3: digits kept, factor b^2/6, bound, stable form against 40-digit roots
rl_rel, rl_bnd = [], []
for rl_b3 in (10 ** 3, 10 ** 5, 10 ** 7, 10 ** 9):
    rl_true = 2 * sp.Integer(3) / (rl_b3 + sp.sqrt(sp.Integer(rl_b3) ** 2 - 12))
    rl_true = float(sp.N(rl_true, 40))
    rl_dd = math.sqrt(float(rl_b3) ** 2 - 12)
    rl_st = 6.0 / (rl_b3 + rl_dd)
    c.true('LAB3 stable root accurate to a few u, b=%g' % rl_b3, abs(rl_st / rl_true - 1) < 4 * U)
    rl_rel.append(abs((rl_b3 - rl_dd) / 2 - rl_true) / rl_true)
    rl_bnd.append(1.5 * U * rl_dd / (2 * rl_st))
    c.true('LAB3 b*b exact, b=%g' % rl_b3, Fr(float(rl_b3) ** 2) == rl_b3 ** 2)
c.true('LAB3 every error below its bound', all(e_ <= b_ for e_, b_ in zip(rl_rel, rl_bnd)))
c.true('LAB3 correct digits about 11, 7, 3, 0', [int(math.floor(-math.log10(e_))) for e_ in rl_rel[:3]] == [11, 7, 3] and rl_rel[3] == 1.0 and rl_bnd[3] > 1)
rel('LAB3 factor d/(b-d) about b^2/6', [b_ / (1.5 * U) for b_ in rl_bnd], [1e6 / 6, 1e10 / 6, 1e14 / 6, 1e18 / 6], 1e-4)
c.true('LAB3 b=1e9: b*b - 12 rounds to b*b', 1e18 - 12 == 1e18 and np.spacing(1e18) == 128)
# Lab 4: c inside (0, 1.5) and decreasing; ratio is e^(1.5-c); e^-20
rl_cs = []
for rl_n in (1, 2, 4, 6, 8):
    rl_R = float(sp.N(sp.exp(R(3, 2)) - sum(R(3, 2) ** j / sp.factorial(j) for j in range(rl_n + 1)), 30))
    rl_cs.append(math.log(rl_R * math.factorial(rl_n + 1) / 1.5 ** (rl_n + 1)))
    c.close('LAB4 bound/error = e^(1.5-c), n=%d' % rl_n, math.exp(1.5) * 1.5 ** (rl_n + 1) / math.factorial(rl_n + 1) / rl_R, math.exp(1.5 - rl_cs[-1]))
c.true('LAB4 c strictly inside (0, 1.5) and decreasing', all(0 < v < 1.5 for v in rl_cs) and all(a_ > b_ for a_, b_ in zip(rl_cs, rl_cs[1:])))
rel('LAB4 first omitted term 20^101/101!', float(sp.N(sp.Integer(20) ** 101 / sp.factorial(101), 20)), 2.7e-29, 0.02)
rel('LAB4 largest term 20^20/20!', 20.0 ** 20 / math.factorial(20), 4.3e7, 0.01)
rel('LAB4 u times the largest term', U * 4.3e7, 5e-9, 0.05)
rl_tot, rl_term = 1.0, 1.0
for rl_j in range(1, 101):
    rl_term = rl_term * -20.0 / rl_j
    rl_tot += rl_term
c.true('LAB4 computed e^-20 is wrong in the first digit, reciprocal is right', abs(rl_tot / math.exp(-20) - 1) > 1 and abs(1 / sum(20.0 ** j / math.factorial(j) for j in range(101)) / math.exp(-20) - 1) < 1e-12)
# Lab 5: orders 2 and 4 for cos, about 1.5 for sqrt, ratio of errors, the constant
for rl_name, rl_fun, rl_lo, rl_hi, rl_I, rl_pt, rl_ps in (('cos', np.cos, 0.0, 2.0, math.sin(2.0), 2.0, 4.0), ('sqrt', np.sqrt, 0.0, 1.0, 2.0 / 3.0, 1.5, 1.5)):
    for rl_rule, rl_ord in ((trap, rl_pt), (simp, rl_ps)):
        rl_e = [abs(rl_rule(rl_fun, rl_lo, rl_hi, n) - rl_I) for n in (8, 16, 32, 64, 128)]
        c.true('LAB5 %s %s order about %g' % (rl_name, rl_rule.__name__, rl_ord), all(abs(math.log2(rl_e[i] / rl_e[i + 1]) - rl_ord) < 0.05 for i in range(4)))
rl_ratio5 = abs(trap(np.cos, 0, 2, 128) - math.sin(2)) / abs(simp(np.cos, 0, 2, 128) - math.sin(2))
rel('LAB5 Simpson about 60000 times more accurate at 128 panels', rl_ratio5, 6.0e4, 0.05)
c.close('LAB5 the constant', ((math.sin(2) - trap(np.cos, 0.0, 2.0, 128)) * 64.0 ** 2, math.sin(2) / 12), (0.075775, 0.075775), 1e-6)
# Lab 6: forward sum stops after 4096; lost tail; errors
rl_kk = np.arange(1, 100001, dtype=np.float32)
rl_tm = np.float32(1) / (rl_kk * rl_kk)
rl_fw = np.cumsum(rl_tm, dtype=np.float32)
rl_bw = np.cumsum(rl_tm[::-1], dtype=np.float32)[-1]
rl_loop = np.float32(0)
for rl_v in rl_tm[:6000]:
    rl_loop = rl_loop + rl_v
c.true('LAB6 cumsum adds term by term', rl_loop == rl_fw[5999])
c.true('LAB6 forward sum is constant from k = 4096', bool(np.all(rl_fw[4095:] == rl_fw[4095])) and rl_fw[4094] != rl_fw[4095])
c.true('LAB6 term 4097 is below half a spacing 2^-24', float(rl_tm[4096]) < 2.0 ** -24 and np.spacing(rl_fw[-1]) == np.float32(2.0 ** -23))
c.close('LAB6 half spacing 5.96e-8, forward sum near 1.6447', (2.0 ** -24, float(rl_fw[-1])), (5.96e-8, 1.6447), 5e-5)
c.close('LAB6 terms lost', 100000 - 4096, 95904)
rel('LAB6 sum of the lost terms', float(np.sum(1.0 / np.arange(4097, 100001, dtype=np.float64) ** 2)), 2.3e-4, 0.03)
c.true('LAB6 backward error below half a spacing', abs(float(np.sum(1.0 / np.arange(1, 100001, dtype=np.float64) ** 2)) - float(rl_bw)) < 2.0 ** -24)

c.done()
