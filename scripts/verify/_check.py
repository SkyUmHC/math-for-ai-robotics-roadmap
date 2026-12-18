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
