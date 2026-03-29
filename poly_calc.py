#!/usr/bin/env python3
"""Polynomial Calculator - Add, multiply, evaluate, differentiate, integrate."""
import sys

class Poly:
    def __init__(self, coeffs):
        self.c = list(coeffs)
        while len(self.c) > 1 and self.c[-1] == 0: self.c.pop()
    @property
    def degree(self): return len(self.c) - 1
    def __repr__(self):
        terms = []
        for i, c in enumerate(self.c):
            if c == 0: continue
            if i == 0: terms.append(f"{c}")
            elif i == 1: terms.append(f"{c}x" if c != 1 else "x")
            else: terms.append(f"{c}x^{i}" if c != 1 else f"x^{i}")
        return " + ".join(terms) if terms else "0"
    def eval(self, x):
        return sum(c * x**i for i, c in enumerate(self.c))
    def __add__(self, o):
        n = max(len(self.c), len(o.c))
        r = [0]*n
        for i, c in enumerate(self.c): r[i] += c
        for i, c in enumerate(o.c): r[i] += c
        return Poly(r)
    def __mul__(self, o):
        r = [0]*(len(self.c)+len(o.c)-1)
        for i, a in enumerate(self.c):
            for j, b in enumerate(o.c): r[i+j] += a*b
        return Poly(r)
    def deriv(self):
        if len(self.c) <= 1: return Poly([0])
        return Poly([i*c for i, c in enumerate(self.c) if i > 0])
    def integrate(self, C=0):
        return Poly([C] + [c/(i+1) for i, c in enumerate(self.c)])
    def roots_newton(self, x0=0, tol=1e-10, max_iter=100):
        d = self.deriv(); x = x0
        for _ in range(max_iter):
            fx = self.eval(x); dx = d.eval(x)
            if abs(dx) < 1e-15: break
            xn = x - fx/dx
            if abs(xn - x) < tol: return xn
            x = xn
        return x

def main():
    p = Poly([1, -3, 2])  # 2x^2 - 3x + 1
    q = Poly([1, 1])       # x + 1
    print("=== Polynomial Calculator ===\n")
    print(f"p(x) = {p}")
    print(f"q(x) = {q}")
    print(f"p + q = {p + q}")
    print(f"p * q = {p * q}")
    print(f"p'(x) = {p.deriv()}")
    print(f"∫p dx = {p.integrate()}")
    print(f"p(2) = {p.eval(2)}")
    print(f"p(5) = {p.eval(5)}")
    root = p.roots_newton(0)
    print(f"Root near 0: x = {root:.10f} (p(x) = {p.eval(root):.2e})")

if __name__ == "__main__":
    main()
