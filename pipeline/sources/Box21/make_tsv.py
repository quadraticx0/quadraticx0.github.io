"""Build points.tsv, levels.tsv, not_isolated.tsv for Box21 from tables_raw.tsv (extract_box.py) and the
Magma logs logs/check_*.log (check_level.m, check_37.m).

Usage (from this directory): python3 -I make_tsv.py
"""
import csv
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from common import genus_X0  # noqa: E402

SRC = 'Box21'
OUT_COLS = ['source', 'N', 'genus', 'point', 'd', 'a', 'b', 'cm', 'multiplicity', 'ref', 'note']

SECTION = {43: '4.1', 53: '4.2', 61: '4.3', 57: '4.4', 65: '4.5', 67: '4.6', 73: '4.7', 37: '5'}

# ---------- Magma evidence ----------
POINT_RE = re.compile(r'^POINT N=(\d+) (\S+) d=(-?\d+) on_model=true j_computed=\[(.*?)\] \((.*?)\) '
                      r'j_equals_printed=(\w+) same_minpoly_as_printed=(\w+) CM_computed=(\S+) CM_printed=(\S+)')
AL_RE = re.compile(r'^AL N=(\d+) (\S+) \[ (.*) \] Qcurve_printed=(\S+)')
magma_pt, magma_al, magma_bad = {}, {}, {}
for N in (43, 53, 61, 57, 65, 67, 73):
    try:
        lines = open('logs/check_%d.log' % N, encoding='utf-8').read().splitlines()
    except FileNotFoundError:
        continue
    for ln in lines:
        m = POINT_RE.match(ln)
        if m:
            magma_pt[(N, m.group(2))] = m.groups()
        m = AL_RE.match(ln)
        if m:
            magma_al[(N, m.group(2))] = m.group(3)
        if 'NOT_ON_COMPUTED_MODEL' in ln or 'WRONG_NUMBER' in ln:
            magma_bad[(N, ln.split()[2])] = ln


def al_text(N, name):
    s = magma_al.get((N, name))
    if s is None:
        return 'AL action: not computed'
    parts = []
    for item in s.split(', '):
        w, act = item.split(':')
        parts.append('%s(P)=%s' % (w, {'P^sigma': 'P^sigma', 'fixes_P': 'P', 'other': 'neither P nor P^sigma'}[act]))
    return 'Magma, Box model: ' + '; '.join(parts)


def qcurve_text(qc):
    if qc in ('NO', '-'):
        return "Box's Q-curve column: NO (not a Q-curve)"
    return "Box's Q-curve column: %s (w(P) = P^sigma)" % qc.replace('w', 'w_').replace(',', ', ')


# ---------- table rows ----------
rows = list(csv.DictReader(open('tables_raw.tsv', encoding='utf-8'), delimiter='\t'))

# corrections (see notes.md)
CORR_D = {(73, 'P_10'): -3}
# printed j of X_0(57) P_2 is wrong; the j of the point with the printed coordinates (see notes.md,
# logs/check_57P2.log, logs/check_57_isog.log, logs/check_57_orbit.log) is (201439*theta - 1008947)/16
CORR_J = {(57, 'P_2'): (Fraction(-1008947, 16), Fraction(201439, 16))}
EXTRA_NOTE = {
    (73, 'P_10'): 'printed theta^2 = -1 is a misprint for -3: the printed coordinates do not satisfy the model '
                  'with theta^2 = -1 but do with theta^2 = -3 (Box X073.m also uses QuadraticField(-3)); CM disc -27 '
                  'needs Q(sqrt(-3)) anyway',
    (57, 'P_2'): 'printed j = (402878 theta + 2212325)/32 is WRONG (not the j of any point of X_0(57) over Q(sqrt(-23)): '
                 'Phi_3(j,Y) and Phi_19(j,Y) have no root there). Correct j = (201439 sqrt(-23) - 1008947)/16: '
                 'computed from the coordinates with the j-map (function field, the point is in the base locus of num/den), '
                 'and w_3(P_1) = P_2 with j(E_1/C_3) = (201439 sqrt(-23) - 1008947)/16 from Phi_3; it has a 3- and a 19-isogeny '
                 'over Q(sqrt(-23)). The LMFDB (modcurve_points) repeats the printed value',
    (73, 'P_8'): 'printed 2nd coordinate (1/55)(-15theta-51) is a misprint for (1/52)(-15theta-51) (as in Box X073.m); '
                 'with 1/52 the point lies on the model; j unaffected',
}
LEVEL_NOTE = {
    43: 'exceptional point (not a pullback of X_0(43)^+(Q), the rank 1 curve 43.a1); isolated',
    57: 'X_0(57) has finitely many quadratic points (Thm 1.1); isolated',
    67: 'X_0(67) has finitely many quadratic points (Thm 1.1; X_0(67)^+ genus 2 rank 2, 10 rational points by BBBLMTV); '
        'isolated. Printed model of X_0(67) in 4.6 is a copy of the X_0(57) model; checked on modeqns(67,1)',
    73: 'X_0(73) has finitely many quadratic points (Thm 1.1; X_0(73)^+ genus 2 rank 2, 10 rational points by BBBLMTV); '
        'isolated',
}
EXCEPTIONAL_73 = {'P_1', 'P_2'}

points, notiso = [], []
for r in rows:
    N = int(r['N'])
    name = r['name']
    if r['theta2'] == '-':
        continue  # rational (degree 1) point, not a quadratic point
    d = CORR_D.get((N, name), int(r['theta2']))
    a, b = CORR_J.get((N, name), (Fraction(r['j_a']), Fraction(r['j_b'])))
    cm = r['cm']
    cm_out = 'no' if cm == 'NO' else cm
    mp = magma_pt.get((N, name))
    bits = []
    if N == 73:
        bits.append(LEVEL_NOTE[73] + ('; exceptional (not from X_0(73)^+(Q))' if name in EXCEPTIONAL_73
                                      else '; pullback of a rational point of X_0(73)^+ (finitely many)'))
    elif N == 67:
        bits.append(LEVEL_NOTE[67] + '; pullback of a rational point of X_0(67)^+ (finitely many)')
    else:
        bits.append(LEVEL_NOTE[N])
    bits.append(qcurve_text(r['qcurve']))
    key = (N, name)
    if (N, name) in magma_bad:
        key = (N, name + 'corr')
    mp = magma_pt.get(key)
    bits.append(al_text(*key))
    if (N, name) in CORR_J:
        bits.append('CM recomputed: %s' % mp[7])
    elif mp:
        jeq, mpeq, cmc = mp[5], mp[6], mp[7]
        if jeq == 'true':
            bits.append('j recomputed from the coordinates with the j-map of Box/Ozman-Siksek modeqns: equal to printed j')
        elif mpeq == 'true':
            bits.append('j recomputed from the coordinates (at a base point of the j-map equations, via the function field): '
                        'same as printed j up to conjugation')
        else:
            bits.append('j recomputed: %s (%s) -- see notes.md' % (mp[3], mp[4]))
        bits.append('CM recomputed: %s' % cmc)
    else:
        bits.append('NOT CHECKED IN MAGMA')
    if (N, name) in EXTRA_NOTE:
        bits.append(EXTRA_NOTE[(N, name)])
    ref = 'arXiv v3: Thm 1.1 and the table of Sec. %s (tables unnumbered; published version not seen)' % SECTION[N]
    points.append([SRC, N, genus_X0(N), name, d, a, b, cm_out, 1, ref, '. '.join(bits)])

for N in (37, 53, 61, 65):
    points.append([SRC, N, genus_X0(N), '-', '', '', '', '', 0,
                   {37: 'arXiv v3 Prop. 5.3, 5.4', 53: 'arXiv v3 Sec. 4.2; Thm 1.1', 61: 'arXiv v3 Sec. 4.3; Thm 1.1',
                    65: 'arXiv v3 Sec. 4.5; Thm 1.1'}[N],
                   {37: 'genus 2 and rk J_0(37)(Q) = 1 (Prop. 5.3), so W_2 = Pic^2 and no quadratic point is isolated',
                    53: 'every quadratic point is a pullback of X_0(53)^+(Q) (53.a1, rank 1): no exceptional points',
                    61: 'every quadratic point is a pullback of X_0(61)^+(Q) (61.a1, rank 1): no exceptional points',
                    65: 'every quadratic point is a pullback of X_0(65)^+(Q) = X_0(65)/w_65 (65.a1, rank 1): '
                        'no exceptional points'}[N]])


def fmt(x):
    return str(x)


order = {37: 0, 43: 1, 53: 2, 57: 3, 61: 4, 65: 5, 67: 6, 73: 7}


def sort_key(p):
    m = re.match(r'P_(\d+)', str(p[3]))
    return (order[p[1]], int(m.group(1)) if m else -1)


points.sort(key=sort_key)
with open('points.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('\t'.join(OUT_COLS) + '\n')
    for p in points:
        f.write('\t'.join(fmt(x) for x in p) + '\n')

# ---------- not isolated ----------
NI = []
# X_0(37): Box Sec. 5
pt37 = {}
for ln in open('logs/check_37.log', encoding='utf-8').read().splitlines():
    m = re.match(r'^POINT N=37 (\S+) d=(-?\d+) j=\[(\S+) \+ \((\S+)\)\*sqrt\((-?\d+)\)\] CM=(\S+) '
                 r'w37\(P\)=P\^sigma:(\w+) w37\(P\)=P:(\w+) hyp\(P\)=P\^sigma:(\w+)', ln)
    if m:
        pt37[m.group(1)] = m.groups()
g = pt37['P_1']
NI.append([SRC, 37, 2, 'P_1', -3, Fraction(g[2]), Fraction(g[3]), 'no' if g[5] == 'NO' else g[5], 1,
           'arXiv v3 Prop. 5.3 (point P_1), Prop. 5.4 (P_{1,0})',
           'P_1 = (1/2(sqrt(-3)+1) : -1 : 1) on y^2 = x^6+8x^5-20x^4+28x^3-24x^2+12x-4; j not printed in the paper, '
           'computed with jFunction(SmallModularCurve(37)) as in Box X037.m; Magma: w_37(P)=P^sigma %s, '
           'hyperelliptic involution(P)=P^sigma %s; Box: w_37 swaps P_{a,0}, a Q-curve' % (g[6], g[8]),
           'genus 2 with rk J_0(37)(Q) = 1, so W_2 = Pic^2 (AV-parametrized); also a fibre of X_0(37) -> X_0(37)/w_37 = 37.a1 (rank 1)'])
g = pt37['R']
NI.append([SRC, 37, 2, 'R', 37, Fraction(g[2]), Fraction(g[3]), 'no' if g[5] == 'NO' else g[5], 1,
           'arXiv v3 Sec. 5, last paragraph',
           'R = (2 : 2 sqrt(37) : 1); printed j = 3260047059360000 sqrt(37) + 19830091900536000, CM by the maximal order of '
           'Q(sqrt(-37)) (disc -148); recomputed j = %s + %s sqrt(37); Magma: w_37(P)=P %s, hyperelliptic involution(P)=P^sigma %s'
           % (g[2], g[3], g[7], g[8]),
           'genus 2 with rk J_0(37)(Q) = 1 (AV-parametrized); also a fibre of the hyperelliptic map x (x(R) = 2)'])
GEN = {43: ('P', -7, '(1/8(sqrt(-7)+3) : 1/8(-sqrt(-7)+5) : 1)', '43.a1', 'Q_C = (0:-1:1)'),
       53: ('P', -11, '(0 : 1/6(-sqrt(-11)+5) : 1 : 1)', '53.a1', 'Q_C = (0:-1:1)'),
       61: ('P', -3, '(0 : 1/2(sqrt(-3)-1) : 1 : 1)', '61.a1', 'Q_C = (-1:1:1)'),
       65: ('P', -1, '(0 : 1 : 1/2(1+i) : 1 : 1)', '65.a1', 'Q_C = (1:0:1)')}
for N, (nm, d, coords, lab, qc) in GEN.items():
    mp = magma_pt[(N, 'P_gen')]
    js = mp[3]
    m = re.match(r'(-?[\d/]+)(?: \+ \((-?[\d/]+)\)\*sqrt\((-?\d+)\))?$', js)
    a = Fraction(m.group(1))
    b = Fraction(m.group(2)) if m.group(2) else Fraction(0)
    cm = mp[7]
    NI.append([SRC, N, genus_X0(N), nm, d, a, b, 'no' if cm == 'NO' else cm, 1,
               'arXiv v3 Sec. %s (generator of J_0(%d)(Q) mod torsion)' % (SECTION[N], N),
               'P = %s with rho(P) = %s, generator of X_0(%d)^+(Q); j not printed in the paper, computed from the coordinates '
               'with the j-map of modeqns (%s); %s' % (coords, qc, N, mp[4], al_text(N, 'P_gen')),
               'fibre of X_0(%d) -> X_0(%d)/w_%d = %s, rank 1' % (N, N, N, lab)])
NI.sort(key=lambda p: (order[p[1]], p[3]))
with open('not_isolated.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('\t'.join(OUT_COLS + ['why']) + '\n')
    for p in NI:
        f.write('\t'.join(fmt(x) for x in p) + '\n')

# ---------- levels ----------
n_iso = {}
for p in points:
    n_iso[p[1]] = n_iso.get(p[1], 0) + int(p[8])
LV = [
    (37, 'no', 'hyp:nonAL;ell:w_37:37.a1:1',
     'genus 2 with rk J_0(37)(Q) = 1 (Prop. 5.3), so W_2 = Pic^2 and every quadratic point is AV-parametrized; the '
     'hyperelliptic involution is not Atkin-Lehner',
     'arXiv v3 Sec. 5, Prop. 5.3 and 5.4'),
    (43, 'no', 'ell:w_43:43.a1:1',
     'w_43 is the only Atkin-Lehner involution, X_0(43) is not hyperelliptic and X_0(43)/w_43 = 43.a1 has rank 1; the '
     'isolated points are the exceptional points of the table (all quadratic points not coming from X_0(43)^+(Q))',
     'Thm 1.1 and table in Sec. 4.1'),
    (53, 'no', 'ell:w_53:53.a1:1',
     'every quadratic point comes from X_0(53)^+(Q) = 53.a1 (rank 1), so none is isolated',
     'Thm 1.1 and Sec. 4.2'),
    (57, 'yes', '-',
     'Box proves that X_0(57) has exactly twelve quadratic points, so all of them are isolated',
     'Thm 1.1 and table in Sec. 4.4'),
    (61, 'no', 'ell:w_61:61.a1:1',
     'every quadratic point comes from X_0(61)^+(Q) = 61.a1 (rank 1), so none is isolated',
     'Thm 1.1 and Sec. 4.3'),
    (65, 'no', 'ell:w_65:65.a1:1',
     'every quadratic point comes from X_0(65)/w_65 = 65.a1 (rank 1) (X_0(65)/w_5 and X_0(65)/w_13 have genus 3), so '
     'none is isolated',
     'Thm 1.1 and Sec. 4.5'),
    (67, 'yes', '-',
     'X_0(67) has finitely many quadratic points (X_0(67)^+ has genus 2 and 10 rational points), all listed in the table, '
     'so all are isolated',
     'Thm 1.1 and table in Sec. 4.6'),
    (73, 'yes', '-',
     'X_0(73) has finitely many quadratic points (X_0(73)^+ has genus 2 and 10 rational points), all listed in the table, '
     'so all are isolated',
     'Thm 1.1 and table in Sec. 4.7'),
]
with open('levels.tsv', 'w', encoding='utf-8', newline='') as f:
    f.write('\t'.join(['source', 'N', 'genus', 'finite', 'families', 'n_isolated', 'reason', 'ref']) + '\n')
    for N, fin, fam, reason, ref in LV:
        if not ref.startswith('arXiv'):
            ref = 'arXiv v3: ' + ref
        f.write('\t'.join([SRC, str(N), str(genus_X0(N)), fin, fam, str(n_iso.get(N, 0)), reason, ref]) + '\n')
print('points:', len(points), 'isolated:', sum(int(p[8]) for p in points), 'not isolated:', len(NI))
