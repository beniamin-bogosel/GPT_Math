"""Interval checks for the spherical cube paper. Python 3.8 or later.
Run with python3 -I check_cube.py. Add --ranges for the parameter box.
"""

from fractions import Fraction
from math import factorial, isqrt
from sys import argv

if not __debug__:
    raise RuntimeError("Enable assertions")
if argv[1:] not in ([], ["--ranges"]):
    raise SystemExit("usage: python3 check_cube.py [--ranges]")
ranges = bool(argv[1:])
B = 10**60


class Interval:
    """Closed interval [lo/B, hi/B] with outward rounding."""

    def __init__(self, lo, hi):
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(x):
        return Interval(-x.hi, -x.lo)

    def __add__(x, y):
        y = Q(y)
        return Interval(x.lo + y.lo, x.hi + y.hi)

    __radd__ = __add__

    def __sub__(x, y):
        return x + (-Q(y))

    def __rsub__(x, y):
        return Q(y) + (-x)

    def __mul__(x, y):
        y = Q(y)
        a = (x.lo * y.lo, x.lo * y.hi, x.hi * y.lo, x.hi * y.hi)
        return Interval(min(a) // B, -((-max(a)) // B))

    __rmul__ = __mul__

    def __truediv__(x, y):
        y = Q(y)
        assert y.lo > 0
        return x * Interval(B * B // y.hi, -((-B * B) // y.lo))

    def __rtruediv__(x, y):
        return Q(y) / x

    def __lt__(x, y):
        return x.hi < Q(y).lo

    def __gt__(x, y):
        return x.lo > Q(y).hi

    def __repr__(x):
        return f"[{x.lo},{x.hi}]/{B}"


def Q(z):
    """Enclose an exact number on the grid, or reuse an interval."""
    if isinstance(z, Interval):
        return z
    assert isinstance(z, (int, str, Fraction))
    w = Fraction(z) * B
    return Interval(w // 1, -((-w) // 1))


def span(left, right):
    return Interval(Q(left).lo, Q(right).hi)


def sqrt(x):
    assert x.lo >= 0
    return Interval(isqrt(x.lo * B), isqrt(x.hi * B) + 1)


def sq(x):
    return x * x


# Taylor polynomials through degree 38, remainder at most 4^39/39!
err = Q(Fraction(4**39, factorial(39)))
coscoef = [Q(Fraction((-1) ** i, factorial(2 * i))) for i in range(20)]
sincoef = [Q(Fraction((-1) ** i, factorial(2 * i + 1))) for i in range(19)]


def series(x, co):
    assert -4 < x < 4
    z = x * x
    v = co[-1]
    for a in co[-2::-1]:
        v = v * z + a
    return v


def cos(x):
    return series(x, coscoef) + span(-err, err)


def sin(x):
    return x * series(x, sincoef) + span(-err, err)


def tan(x):
    return sin(x) / cos(x)


# Constants and scalar functions. The elementary bound 3 < pi < 4
# identifies the sine zero and the decreasing branch of cosine.
pl = Q("3.14159265358979323")
ph = Q("3.14159265358979324")
assert sin(pl) > 0 and sin(ph) < 0, "Pi bracket unresolved. Check grid precision."
pi = span(pl, ph)
A = 2 * pi / 3
p0, p1 = Q("4.92383766936309"), Q("4.92383766936310")
assert cos(p0 / 4) > Q(1) / 3 > cos(p1 / 4)
p = span(p0, p1)
b = sqrt(Q(2) / 3)
c = span(".1049", ".1051") if ranges else Q(".105")
lam = span(".20698", ".20702") if ranges else Q(".207")
q = (p - 2 * c) / A


def C(a):
    return sqrt(a * (4 * pi - a))


def H(ell):
    return 4 * tan(ell / 2) - 2 * ell


def D(ell):
    return pi - sqrt(pi * pi - ell * ell)


def R(n):
    return p + (4 - n) * c


def s(n):
    return (R(n) - C(A)) / b


def poly(n, a, L):  # sufficient for P_n(a) > L
    assert 0 < a < 2 * pi and 0 < L < 2 * pi
    return cos(L / (2 * n)) * cos((pi - a / 2) / n) - cos(pi / n)


def gap(n, a, u):
    return C(a + 2 * u) - b * u - R(n) + q * (A - a)


# Face deletion and the small-area estimates.
m = span(".049", ".051") if ranges else Q(".05")
assert 6 * p * m / C(m) + A < 2 * pi and 2 * C(m) / 5 > q * m
assert (1 - b * lam) * C(m) > q * m + 5 * c
assert C(Q("1.1")) > q * Q("1.1") + 5 * c
assert (1 - b * lam) * C(Q("1.1")) > q * Q("1.1") + 4 * c
assert (1 + b * lam) * C(Q("1.1")) > q * Q("1.1") + 5 * c
assert (1 + b * lam) * C(A) > R(1) and Q("1.1") / C(Q("1.1")) > lam
assert (1 - b * lam) * 2 * pi > R(2)
assert A + Q("2.56") < 2 * pi and Q("1.1") > 2 * pi * lam * lam / (1 + lam * lam)
# Reflection and regular polygon comparison.
assert lam * R(2) / (1 - b * lam) < Q("1.28")
assert lam * R(3) / (1 - b * lam) < Q("1.253")
assert C(A + Q("2.56")) - b * Q("1.28") > C(A)
for a in [Q("1.1"), A]:
    assert C(a) + b * lam * sqrt(a * (2 * pi - a)) > q * a + 4 * c
for a in [Q("1.1"), Q("1.8")]:
    for v in [0, Q("1.253")]:
        assert gap(3, a, v) > 0
for v in [0, Q("1.253")]:
    assert gap(7, A, v) > 0
u = {3: Q(".58"), 4: Q(".33"), 5: Q(".2"), 6: Q(".1")}
assert (2 * pi - Q("1.8")) / C(Q("1.8")) < q - b
for n, upper in u.items():
    assert 0 < s(n) < A and A + upper < 2 * pi
    for v in [upper, Q("1.253")]:
        for a in [Q("1.8"), A]:
            assert gap(n, a, v) > 0
    assert C(A + 2 * upper) - b * upper > C(A)
    if n != 4:
        for y in [-s(n), upper]:
            assert poly(n, A + y, R(n) + b * y) > 0
print("Area, reflection and polygon endpoint checks passed.")
# Truncation on a positive arc. Check y at both ends by concavity.
l0 = Q("1.247")
assert l0 < 2 * pi * lam / (1 + lam * lam)
assert lam * l0 > s(5) and 2 * lam * l0 > s(3)


def split(z):
    mid = (z.lo + z.hi) // 2
    assert z.lo < mid < z.hi, f"Cannot bisect {z}. Increase the grid precision."
    return Interval(z.lo, mid), Interval(mid, z.hi)


def saturated(n, ell, t, depth=0):
    # x ranges from lambda*ell to D(ell). Use t in [0,1].
    X = lam * ell + t * (D(ell) - lam * ell)
    if H(ell) > 0 and X > 0 and A - s(n) - X + lam * ell > 0:
        ok = True
        for y in [-s(n), u[n]]:
            area = A + y - X + lam * ell
            level = R(n) + b * y - X * X / H(ell)
            if not (
                0 < level < 2 * pi and 0 < area < 2 * pi and poly(n, area, level) > 0
            ):
                ok = False
                break
        if ok:
            return 1
    assert depth < 45, (ell, t)
    if depth % 2 == 0:
        return sum(saturated(n, z, t, depth + 1) for z in split(ell))
    return sum(saturated(n, ell, z, depth + 1) for z in split(t))


for n in (3, 4):
    assert s(n) / lam < pi
    boxes = saturated(n, span(l0, s(n) / lam), span(0, 1))
    print("Truncated arc, n =", n, "boxes", boxes)
# Square near equality.
assert s(4) < Q(".295")
assert q - b > Q(".26") * Q(".59")
v = (pi - (A - Q(".295")) / 2) / 4
k = cos(pi / 4)
W = sqrt(sq(cos(v)) - k * k)
assert k / 8 * (1 / (sq(cos(v)) * W) + sq(sin(v)) / (W * W * W)) < Q(".52")
M = Q("1.74")
assert p + b * u[4] < Q("5.194")
assert Q(".26") * Q("5.194") * H(M) / M < 1
d = Q("1.67") if ranges else Q("1.71")
assert M - Q(".26") * sq(u[4]) > d and Q("5.194") < 4 * d


def quad(y, depth=0):
    e = (p + b * y - d) / 3
    g = cos((A + y) / 2)
    i = 1 / (2 * cos(d / 2) * cos(e / 2))
    j = i * (cos(d) + cos(e)) / 2
    k = 1 / (1 + cos(e))
    m = k * cos(e)
    # Weighted half-angle estimate, valid for every diagonal.
    if (
        0 < e < d
        and 0 < g < 1
        and i > 0
        and j > 0
        and k > 0
        and m > 0
        and 4 * (i + 2 * k) * (j + 2 * m) > 5 + 4 * g
    ):
        return 1
    assert depth < 25, y
    return sum(quad(z, depth + 1) for z in split(y))


print("Long-side intervals", quad(span("-.295", ".33")))
print("All checks passed.")
