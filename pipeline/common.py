"""Shared helpers: genus of X_0(N), quadratic field data, j-invariant display, JSON output."""
import json
from collections import OrderedDict
from fractions import Fraction


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def legendre_kronecker(a, p):
    """Kronecker symbol (a/p) for an odd prime p."""
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def genus_X0(N):
    """Genus of X_0(N) by the standard formula (Diamond-Shurman, Theorem 3.1.1 and Figure 3.4)."""
    f = factor(N)
    index = N
    for p in f:
        index = index * (p + 1) // p
    if N % 4 == 0:
        nu2 = 0
    else:
        nu2 = 1
        for p in f:
            nu2 *= 1 if p == 2 else 1 + legendre_kronecker(-1, p)
    if N % 9 == 0:
        nu3 = 0
    else:
        nu3 = 1
        for p in f:
            # Kronecker symbol (-3/2) = -1, so a factor 2 || N kills the elliptic points of order 3
            nu3 *= 1 if p == 3 else (0 if p == 2 else 1 + legendre_kronecker(-3, p))
    # number of cusps: sum over d | N of phi(gcd(d, N/d))
    def phi(n):
        r = n
        for p in factor(n):
            r = r // p * (p - 1)
        return r
    from math import gcd
    cusps = sum(phi(gcd(dd, N // dd)) for dd in range(1, N + 1) if N % dd == 0)
    g = 1 + Fraction(index, 12) - Fraction(nu2, 4) - Fraction(nu3, 3) - Fraction(cusps, 2)
    assert g.denominator == 1
    return int(g)


def field_info(d):
    """Q(sqrt(d)) for squarefree d: discriminant, LMFDB label, display name."""
    D = d if d % 4 == 1 else 4 * d
    label = '2.%d.%d.1' % (0 if D < 0 else 2, abs(D))
    return OrderedDict([('d', d), ('disc', D), ('lmfdb', label), ('display', 'Q(√%d)' % d)])


def j_display(a, b, d):
    """Plain-text j = a + b*sqrt(d) (a, b rational): "B√d + A" or "(B√d + A)/D" over a common denominator D,
    with the sqrt term first as in the source tables."""
    from math import lcm
    a, b = Fraction(a), Fraction(b)
    if b == 0:
        s = str(a)
    else:
        D = lcm(a.denominator, b.denominator)
        A, B = int(a * D), int(b * D)
        s = ('%d√%d' % (B, d)) if abs(B) != 1 else ('%s√%d' % ('-' if B < 0 else '', d))
        if A > 0:
            s += ' + %d' % A
        elif A < 0:
            s += ' − %d' % (-A)
        if D > 1:
            s = '(%s)/%d' % (s, D)
    return s.replace('-', '−')


def write_json(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')
