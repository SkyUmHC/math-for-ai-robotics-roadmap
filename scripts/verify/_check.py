"""Tiny assertion helper for the per-week verification scripts.

Each scripts/verify/wNN.py recomputes every number that the new lesson material states.

    from _check import Checker
    c = Checker(3)
    c.close('D1 worked example 1: projection', p, [3, 3, 3])
    c.true('D2 residual is orthogonal to the columns', abs(A.T @ r).max() < 1e-12)
    c.done()
"""
import sys
import numpy as np

class Checker:
    def __init__(self, week):
        self.week, self.n, self.failed = week, 0, []

    def true(self, label, cond):
        self.n += 1
        if not bool(cond):
            self.failed.append(label)

    def close(self, label, got, want, tol=1e-9):
        self.n += 1
        try:
            ok = np.allclose(np.asarray(got, dtype=complex), np.asarray(want, dtype=complex), atol=tol, rtol=tol)
        except Exception:
            ok = False
        if not ok:
            self.failed.append('%s: got %r, expected %r' % (label, got, want))

    def exact(self, label, got, want):
        """Exact comparison for sympy numbers, expressions and matrices."""
        import sympy as sp
        self.n += 1
        g, w = sp.sympify(got), sp.sympify(want)
        if isinstance(g, sp.MatrixBase) or isinstance(w, sp.MatrixBase):
            ok = isinstance(g, sp.MatrixBase) and isinstance(w, sp.MatrixBase) and g.shape == w.shape \
                and (g - w).applyfunc(sp.simplify) == sp.zeros(*g.shape)
        else:
            ok = sp.simplify(g - w) == 0
        if not ok:
            self.failed.append('%s: got %s, expected %s' % (label, got, want))

    def done(self):
        if self.failed:
            print('week %02d: %d of %d checks FAILED' % (self.week, len(self.failed), self.n))
            for f in self.failed:
                print('  -', f)
            sys.exit(1)
        print('week %02d: %d checks passed' % (self.week, self.n))


_NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'

def same_output(got, want, loose=False):
    """Compare a program's printed output with its documented output.

    The text between numbers must match exactly. Numbers must agree to a relative 1e-3 (the last
    printed digit may round differently), except values below 1e-6 in size: those are rounding-level
    results that depend on the floating-point library, so only their sign and order of magnitude
    (within a factor of 30) must agree. With loose=True every non-integer number is compared that
    way: use it for experiments whose printed values are rounding errors (for example the loss of
    orthogonality of classical Gram-Schmidt). Returns (ok, reason)."""
    import math, re
    g, w = got.strip(), want.strip()
    if re.split(_NUM, g) != re.split(_NUM, w):
        return False, 'text differs'
    for a, b in zip(re.findall(_NUM, g), re.findall(_NUM, w)):
        x, y = float(a), float(b)
        if x == y:
            continue
        if abs(y) < 1e-6 or (loose and not (float(y).is_integer() and float(x).is_integer())):
            if x == 0 or y == 0 or (x > 0) != (y > 0) or abs(math.log10(abs(x) / abs(y))) > math.log10(30):
                return False, '%s vs %s' % (a, b)
        elif abs(x - y) > 1e-3 * abs(y):
            return False, '%s vs %s' % (a, b)
    return True, ''
