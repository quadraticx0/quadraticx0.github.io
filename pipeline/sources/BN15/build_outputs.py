#!/usr/bin/env python3
"""Build points.tsv, levels.tsv, not_isolated.tsv for BN15 from
  raw_tables.tsv            (parse_bn15.py: the tables of arXiv v7)
  jcheck.log                (jcheck.m: j-invariant and CM of every table point, Magma jInvariant(P, N))
  recompute_logs/N.log      (recompute_exceptional.m: independent recomputation of all exceptional points)
  alcheck.log               (alcheck.m: Atkin-Lehner involutions w_d with w_d(P) = P^sigma)
  extra_checks.log          (extra_checks.m: published-version points and misprints)
and check that the table points coincide (up to Galois conjugation, exactly) with the recomputed ones.
Usage: python3 -I build_outputs.py
"""
import csv, os, re, sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = 'BN15'
GENUS = {22: 2, 23: 2, 26: 2, 28: 2, 29: 2, 30: 3, 31: 2, 33: 3, 35: 3, 39: 3, 40: 3, 41: 3, 46: 5, 47: 4,
         48: 3, 50: 2, 59: 5, 71: 6}
LEVELS = sorted(GENUS)
TABLE = {N: i + 1 for i, N in enumerate(LEVELS)}   # Table k of both the published version and arXiv v7
HYP = {22: 'w_11', 23: 'w_23', 26: 'w_26', 28: 'w_7', 29: 'w_29', 30: 'w_15', 31: 'w_31', 33: 'w_11',
       35: 'w_35', 39: 'w_39', 40: 'nonAL', 41: 'w_41', 46: 'w_23', 47: 'w_47', 48: 'nonAL', 50: 'w_50',
       59: 'w_59', 71: 'w_71'}


class Qd:
    """a + b*sqrt(d) with rational a, b."""
    def __init__(self, a, b, d):
        self.a, self.b, self.d = F(a), F(b), d

    def _c(self, o):
        return o if isinstance(o, Qd) else Qd(o, 0, self.d)

    def __add__(self, o):
        o = self._c(o); return Qd(self.a + o.a, self.b + o.b, self.d)
    __radd__ = __add__

    def __neg__(self):
        return Qd(-self.a, -self.b, self.d)

    def __sub__(self, o):
        return self + (-self._c(o))

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        return Qd(self.a * o.a + self.d * self.b * o.b, self.a * o.b + self.b * o.a, self.d)
    __rmul__ = __mul__

    def __truediv__(self, o):
        o = self._c(o)
        n = o.a * o.a - self.d * o.b * o.b
        return self * Qd(o.a / n, -o.b / n, self.d)

    def __rtruediv__(self, o):
        return self._c(o) / self

    def conj(self):
        return Qd(self.a, -self.b, self.d)

    def key(self):
        return (self.a, self.b)

    def __repr__(self):
        return 'Qd(%s,%s;%d)' % (self.a, self.b, self.d)


def ev(expr, d):
    e = re.sub(r'(\d+)', r'F(\1)', expr)
    return Qd(0, 0, d) + eval(e, {'F': F, 'w': Qd(0, 1, d)})


def seq(s):
    return [F(t.strip()) for t in s.strip('[] ').split(',')]


def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else '%d/%d' % (x.numerator, x.denominator)


def pname(p):
    return re.sub(r'P_\{(\d+)\}', r'P_\1', p)


def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, 'raw_tables.tsv')), delimiter='\t'))
    # j and CM of every table point
    jt = {}
    for l in open(os.path.join(HERE, 'jcheck.log')):
        m = re.match(r'PT N=(\d+) name=(\S+) d=(-?\d+) on=(\w+)(?: xrat=(\w+) j=.* jseq=(\[[^\]]*\]) jmin=.* cm=(-?\d+) cmprinted=(\S+))?', l)
        if m:
            jt[(int(m.group(1)), m.group(2))] = m.groups()
    # independent recomputation
    rec = {}
    for N in LEVELS:
        pts = []
        for l in open(os.path.join(HERE, 'recompute_logs', '%d.log' % N)):
            m = re.match(r'QPT N=(\d+) d=(-?\d+) .*xseq=(\[[^\]]*\]) yseq=(\[[^\]]*\]) xmin=\S+ (.*)$', l)
            if m:
                d = int(m.group(2))
                x, y = seq(m.group(3)), seq(m.group(4))
                pts.append((d, Qd(x[0], x[1], d), Qd(y[0], y[1], d), m.group(5)))
        assert any('SEARCH_DONE' in l for l in open(os.path.join(HERE, 'recompute_logs', '%d.log' % N))), N
        rec[N] = pts
    # Atkin-Lehner fibres
    al = {}
    for l in open(os.path.join(HERE, 'alcheck.log')):
        m = re.match(r'AL N=(\d+) name=(\S+) fibre_of=\[([^\]]*)\]', l)
        if m:
            al[(int(m.group(1)), m.group(2))] = [int(t) for t in m.group(3).split(',') if t.strip()]

    problems = []
    out_pts, out_not, out_lev = [], [], []
    for N in LEVELS:
        g = GENUS[N]
        lrows = [r for r in rows if int(r['N']) == N and r['point'] != '-']
        assert int(next(r for r in rows if int(r['N']) == N)['genus']) == g
        # match table points with recomputed points (exact coordinates, up to conjugation)
        unmatched = list(range(len(rec[N])))
        for r in lrows:
            d = int(r['d'])
            x, y = ev(r['x_magma'], d), ev(r['y_magma'], d)
            if N == 48:   # paper's model Y^2 = x^8+14x^4+1 is the simplified model: y = (Y + x^4 + 1)/2
                y = (y + x * x * x * x + 1) / 2
            hit = [i for i in unmatched if rec[N][i][0] == d and
                   ((rec[N][i][1].key(), rec[N][i][2].key()) in [(x.key(), y.key()), (x.conj().key(), y.conj().key())])]
            if len(hit) != 1:
                problems.append('N=%d %s: %d matches in recomputation' % (N, r['point'], len(hit)))
            else:
                unmatched.remove(hit[0])
            r['_rec'] = rec[N][hit[0]][3] if hit else ''
        for i in unmatched:
            problems.append('N=%d: recomputed point not in table: %s' % (N, rec[N][i]))
        # no two rows are the same closed point (would already show up as a double match above)
        ref = 'Table %d (published; same in arXiv v7)' % TABLE[N]
        n_iso = 0
        for r in lrows:
            name = pname(r['point'])
            d = int(r['d'])
            coords = 'model point (x, y) = (%s, %s), w = sqrt(%d)' % (r['x_magma'], r['y_magma'], d)
            if N == 48:
                # cusps, not CM points
                out_not.append([SRC, N, g, name, d, '', '', 'cusp', 1, ref,
                                'printed CM -16; %s on the printed model y^2 = x^8+14x^4+1 (= Magma model y^2-(x^4+1)y = 3x^4 '
                                'with y = %s)' % (coords, 3 if r['y_magma'] == '4' else -1),
                                'cusp, not a CM point: the closed point is one of the two cusps of X_0(48) over Q(i) '
                                '(denominators 4 and 12; Magma CuspPlaces(SmallModularCurve(48),48,4|12)); no elliptic curve '
                                'with j = 287496 has a 3-isogeny over Q(i). Excluded (cusps are not listed).'])
                continue
            k = (N, r['point'])
            jj = jt[k]
            assert jj[3] == 'true' and jj[4] == 'false', k   # on the curve, x irrational
            j = seq(jj[5])
            cm = int(jj[6])
            cmp = r['cm_printed']
            cms = 'no' if cm == 0 else str(cm)
            if cms != cmp:
                problems.append('N=%d %s: CM printed %s, computed %s' % (N, name, cmp, cms))
            # recomputed j must be j or its conjugate
            mj = re.search(r'jseq=(\[[^\]]*\])', r['_rec'])
            if not mj:
                problems.append('N=%d %s: no recomputed j' % (N, name))
            else:
                jr = seq(mj.group(1))
                if not (jr == j or (jr[0] == j[0] and jr[1] == -j[1])):
                    problems.append('N=%d %s: recomputed j differs' % (N, name))
            notes = [coords + ' (Magma SmallModularCurve(%d), same as printed model)' % N]
            fib = al.get(k, [])
            if fib:
                notes.append('fibre of X_0(%d) -> X_0(%d)/w_%s (Magma check alcheck.m; finitely many such points since J_0(%d)(Q) is finite)'
                             % (N, N, ' and of -> X_0(%d)/w_'.join(map(str, fib)) % ((N,) * (len(fib) - 1)), N))
                if len(fib) == 2:
                    from math import gcd
                    d1, d2 = fib
                    assert 'w_%d' % (d1 * d2 // gcd(d1, d2) ** 2) == HYP[N], (N, fib)
                    notes.append('hence fixed by w_%d*w_%d = %s, the hyperelliptic involution (Weierstrass point with irrational x)'
                                 % (d1, d2, HYP[N]))
                if (N, name) in (('22', 'P_7'), ('22', 'P_8')) or (N == 22 and name in ('P_7', 'P_8')):
                    notes.append('BN15 Remark 17 (arXiv v6-v7) says the same; the published Remark 17 (and arXiv v1-v5) names P_9, P_10 instead, which is wrong (they are not w_2-fibres)')
                if N == 30 and name in ('P_3', 'P_4', 'P_5', 'P_6'):
                    notes.append('cf. BN15 Remark 18 (rational points on X_0(30)/w_6)')
                if N == 39 and name in ('P_3', 'P_4'):
                    notes.append('cf. BN15 Remark 19 (Q-points on X_0(39)/w_3)')
            if N == 22 and name in ('P_13', 'P_14', 'P_15', 'P_16'):
                notes.append('not in the published version (added in arXiv v6, 2019)')
            if N == 26 and name in ('P_11', 'P_12'):
                notes.append('not in the published version (added in arXiv v6, 2019)')
            if N == 46:
                notes.append('not in the published version, which says X_0(46) has no exceptional points (added in arXiv v6, 2019)')
            if N == 23:
                pub = {'P_5': 'P_7', 'P_6': 'P_8', 'P_7': 'P_10', 'P_8': 'P_11'}
                if name in pub:
                    notes.append('called %s in the published version' % pub[name])
            if N == 29 and name == 'P_2':
                notes.append('published version and arXiv v1-v6 print y = w - 1 (not on the curve); arXiv v7 corrects it to y = -1')
            if N == 39 and name == 'P_3':
                notes.append('arXiv tex has \\frac 1 32(-21w+7), read as (1/32)(-21w+7) as in the published version; '
                             'only this reading lies on the curve')
            n_iso += 1
            pref = ref
            if (N == 22 and name in ('P_13', 'P_14', 'P_15', 'P_16')) or (N == 26 and name in ('P_11', 'P_12')) or N == 46:
                pref = 'Table %d of arXiv v7 (not in the published Table %d)' % (TABLE[N], TABLE[N])
            if N == 23 and name in ('P_5', 'P_6', 'P_7', 'P_8'):
                pref = 'Table 2 of arXiv v7 (= %s of the published Table 2)' % {'P_5': 'P_7', 'P_6': 'P_8', 'P_7': 'P_10', 'P_8': 'P_11'}[name]
            if N == 29 and name == 'P_2':
                pref = 'Table 5 of arXiv v7 (misprinted in the published Table 5)'
            out_pts.append([SRC, N, g, name, d, fr(j[0]), fr(j[1]), cms, 1, pref, '; '.join(notes)])
        if n_iso == 0:
            note = 'no exceptional quadratic points (%s)' % ref
            if N == 48:
                note = ('the two points printed in Table 15 (CM -16) are the two cusps of X_0(48) over Q(i); '
                        'X_0(48) has no non-cuspidal exceptional quadratic points')
            out_pts.append([SRC, N, g, '-', '', '', '', '', 0, ref, note])
        fam = 'hyp:%s' % HYP[N]
        invo = 'a non-Atkin-Lehner involution (Ogg)' if N in (40, 48) else HYP[N]
        reason = ('X_0(%d) is hyperelliptic of genus %d (hyperelliptic involution %s) and J_0(%d)(Q) is finite (BN15 Section 2), '
                  'so no quadratic point is AV-parametrized and the only P^1-parametrized ones are the fibres of the '
                  'hyperelliptic map (rational x on the model); the isolated ones are exactly the points BN15 calls exceptional, '
                  'all of which (CM ones included) are listed in %s' % (N, g, invo, N, ref))
        if N == 48:
            reason += ', except that the two points listed there are cusps, so there are none'
        if n_iso == 0 and N != 48:
            reason += ' (the table says there are none)'
        out_lev.append([SRC, N, g, 'no', fam, n_iso, reason + '.',
                        'Section 2 (Proposition 3: J_0(n)(Q) = C_J, rank 0 by 2-descent) and %s' % ref])

    # published-version-only points of X_0(23) (rational x: fibres of the hyperelliptic map)
    for l in open(os.path.join(HERE, 'extra_checks.log')):
        m = re.match(r'PUB23 (\S+)\(pub\) d=(-?\d+) x=(\S+) y=(.*?) on=true j=\S+ jseq=(\[[^\]]*\]) cm=(-?\d+)', l)
        if m:
            j = seq(m.group(5))
            out_not.append([SRC, 23, 2, m.group(1).replace('P', 'P_') + ' (published numbering)', int(m.group(2)), fr(j[0]), fr(j[1]), m.group(6), 1,
                            'Table 2 of the published version and arXiv v1-v3 only (removed in arXiv v4)',
                            'model point (x, y) = (%s, %s); the arXiv comment calls these "three points too many on X_0(23)"'
                            % (m.group(3), m.group(4)),
                            'x-coordinate rational: fibre of the hyperelliptic map X_0(23) -> X_0(23)/w_23 = P^1 '
                            '(P^1-parametrized), not exceptional'])

    hdr = ['source', 'N', 'genus', 'point', 'd', 'a', 'b', 'cm', 'multiplicity', 'ref', 'note']
    with open(os.path.join(HERE, 'points.tsv'), 'w') as f:
        f.write('\t'.join(hdr) + '\n')
        for r in out_pts:
            f.write('\t'.join(map(str, r)) + '\n')
    with open(os.path.join(HERE, 'not_isolated.tsv'), 'w') as f:
        f.write('\t'.join(hdr + ['why']) + '\n')
        for r in out_not:
            f.write('\t'.join(map(str, r)) + '\n')
    with open(os.path.join(HERE, 'levels.tsv'), 'w') as f:
        f.write('\t'.join(['source', 'N', 'genus', 'finite', 'families', 'n_isolated', 'reason', 'ref']) + '\n')
        for r in out_lev:
            f.write('\t'.join(map(str, r)) + '\n')
    print('levels: %d, isolated points: %d, not isolated rows: %d' %
          (len(out_lev), sum(r[8] for r in out_pts), len(out_not)))
    for N in LEVELS:
        print(N, sum(r[8] for r in out_pts if r[1] == N))
    if problems:
        print('PROBLEMS:')
        for p in problems:
            print('  ' + p)
        sys.exit(1)
    print('all table points match the independent recomputation exactly; CM discriminants agree')


if __name__ == '__main__':
    main()
