"""Write points.tsv, levels.tsv, not_isolated.tsv for the MISC staging directory (N = 77, 91, 125, 169)."""
import csv

BAL = 'arXiv:2111.11399v2, Thm 3.2 and the (unnumbered) table of quadratic points in "Magma Output", Sec. 3'
VUK = 'arXiv:2203.10672v1, Sec. 13.4-13.6'
BNP125 = 'arXiv:2206.08891v3 (final version; Math. Comp. 93 (2024) 841-862), Thm 1.5 and Table 7.1'
BNP169 = 'arXiv:2206.08891v3 (final version; Math. Comp. 93 (2024) 841-862), Thm 1.5 and Table 7.2'

pb77 = 'pullback of a rational point on X_0(77)^+ (Table 4); X_0(77) has finitely many quadratic points, so isolated'
rows = [
 ('Bal21', 77, 7, 'P_1', -19, '-884736', '0', '-19', 1, BAL, pb77),
 ('Bal21', 77, 7, 'P_2', -19, '-884736', '0', '-19', 1, BAL, pb77 + '; P_1 and P_2 are swapped in the code x077.m of the source'),
 ('Bal21', 77, 7, 'P_3', -7, '-3375', '0', '-7', 1, BAL, pb77),
 ('Bal21', 77, 7, 'P_4', -7, '16581375', '0', '-28', 1, BAL, pb77),

 ('Vuk22', 91, 7, 'P', 13, '-5179536506880', '1436544958464', '-91', 1, VUK + ' (point P with alpha = (17+5*sqrt(13))/18)',
  'the only quadratic point printed in the source (coordinates only, called "CM"); fixed by w_91, so not a pullback. j and D not printed: computed here as a root of H_{-91} in Q(sqrt 13) (w_91-fixed points have CM by disc -91 (h=2) or -364 (h=6); only -91 fits a point over Q(sqrt 13))'),
 ('Vuk22', 91, 7, 'pullback(D=-3)', -3, '0', '0', '-3', 2, VUK + '; Galbraith 2002 Sec. 9 table',
  'NOT LISTED IN THE SOURCE: the source proves the 8 non-exceptional quadratic points are the pullbacks of the 10 rational points of X_0(91)^+ (BBBM21 Ex. 7.1), 2 of which are cusps. Galbraith (JTNB 14 (2002) p. 216) identifies 2 of the rational points as Heegner points of disc -3, giving 2 points over Q(sqrt -3) with j = 0 (7 and 13 split in Q(sqrt -3))'),
 ('Vuk22', 91, 7, 'pullback(D=-12)', -3, '54000', '0', '-12', 2, VUK + '; Galbraith 2002 Sec. 9 table',
  'NOT LISTED IN THE SOURCE: pullbacks of the 2 Heegner points of disc -12 on X_0(91)^+ (Galbraith 2002 p. 216)'),
 ('Vuk22', 91, 7, 'pullback(D=-27)', -3, '-12288000', '0', '-27', 2, VUK + '; Galbraith 2002 Sec. 9 table',
  'NOT LISTED IN THE SOURCE: pullbacks of the 2 Heegner points of disc -27 on X_0(91)^+ (Galbraith 2002 p. 216)'),
 ('Vuk22', 91, 7, 'pullback(exc,(3,7))', -87, '-27048390693611915236875/16384', '6098504215856136863625/16384', 'no', 1,
  VUK + '; j from Galbraith 2002 Sec. 9 (j_1, point (3,7) on his model of X_0^+(91))',
  'NOT LISTED IN THE SOURCE. j = j_1 of Galbraith; Arul-Mueller (arXiv:2205.14744, Thm 1.3) misprint it with an extra digit (270483906936119115236875). Checked: K-rational 7-isogeny then 13-isogeny from E to E^sigma (jcheck91_corrected.m); j not integral, so non-CM'),
 ('Vuk22', 91, 7, 'pullback(exc,(3/2,7/8))', -87, '8366877442964720618049886816125/4951760157141521099596496896', '32028251460268098916979319375/4951760157141521099596496896', 'no', 1,
  VUK + '; j from Galbraith 2002 Sec. 9 (j_2, point (3/2,7/8) on his model of X_0^+(91))',
  'NOT LISTED IN THE SOURCE. j = j_2 of Galbraith (denominator 2^92); Arul-Mueller (arXiv:2205.14744, Thm 1.3) print the rational part with the wrong sign (-8366877442964720618049886816125). Checked: K-rational 7-isogeny then 13-isogeny from E to E^sigma (jcheck91_corrected.m); j not integral, so non-CM'),

 ('BNP24', 125, 8, 'P_1', -1, '287496', '0', '-16', 1, BNP125, ''),
 ('BNP24', 125, 8, 'P_2', 509, '-2140988208276499951039156514868631437312/161051', '94897633897841092841200334676012564480/161051', 'no', 1, BNP125 + '; j_509 printed in Sec. 1 after Thm 1.5',
  'j = j_509 (161051 = 11^5). arXiv v2 printed the rational part as +2140988...312 (misprint, corrected in v3); v3 value verified: non-backtracking chain of three K-rational 5-isogenies from E to E^sigma (jchecks.m), the v2 value has no K-rational 5-isogeny. Same value in Galbraith 2002 Sec. 10 and Arul-Mueller Prop. 1.2, so the point was known before (contrary to "appears not to have been previously known")'),
 ('BNP24', 125, 8, 'P_3', -11, '-32768', '0', '-11', 1, BNP125, ''),
 ('BNP24', 125, 8, 'P_4', -1, '1728', '0', '-4', 1, BNP125, ''),
 ('BNP24', 125, 8, 'P_5', -19, '-884736', '0', '-19', 1, BNP125, ''),

 ('BNP24', 169, 8, 'P_1', -1, '287496', '0', '-16', 1, BNP169, ''),
 ('BNP24', 169, 8, 'P_2', -1, '1728', '0', '-4', 1, BNP169, ''),
 ('BNP24', 169, 8, 'P_3', -3, '54000', '0', '-12', 1, BNP169, ''),
 ('BNP24', 169, 8, 'P_4', -3, '0', '0', '-3', 1, BNP169, ''),
 ('BNP24', 169, 8, 'P_5', -3, '-12288000', '0', '-27', 1, BNP169, ''),
 ('BNP24', 169, 8, 'P_6', -43, '-884736000', '0', '-43', 1, BNP169, ''),
]
hdr = ['source', 'N', 'genus', 'point', 'd', 'a', 'b', 'cm', 'multiplicity', 'ref', 'note']
with open('points.tsv', 'w', newline='') as f:
    f.write('\t'.join(hdr) + '\n')
    for r in rows:
        assert len(r) == len(hdr)
        assert not any('\t' in str(x) or '\n' in str(x) for x in r)
        f.write('\t'.join(str(x) for x in r) + '\n')

with open('not_isolated.tsv', 'w', newline='') as f:
    f.write('\t'.join(hdr + ['why']) + '\n')

lv = [
 ('Bal21', 77, 7, 'yes', '-', 4,
  'X_0(77) is neither hyperelliptic nor bielliptic, so its quadratic points are finitely many and all isolated; Balcik proves every quadratic point is a pullback of X_0(77)^+(Q) (Thm 3.2), which has 6 points (Table 4), 2 of them images of the 4 rational cusps, leaving the 4 points of the table',
  BAL + '; Table 4 (X_0(77)^+(Q))'),
 ('Vuk22', 91, 7, 'yes', '-', 9,
  'X_0(91) is neither hyperelliptic nor bielliptic, so all quadratic points are isolated; Vukorepa proves they are the w_91-fixed CM pair P and the 8 pullbacks of the non-cuspidal points of X_0(91)^+(Q) (10 points, BBBM21 Ex. 7.1); only P is printed in the source, the 8 pullbacks (6 CM over Q(sqrt -3), 2 non-CM over Q(sqrt -87)) are filled in from Galbraith 2002 Sec. 9 and checked here',
  VUK + '; X_0(91)^+(Q): Balakrishnan-Besser-Bianchi-Mueller, Israel J. Math. 243 (2021), Ex. 7.1; j-invariants: Galbraith, JTNB 14 (2002), Sec. 9'),
 ('BNP24', 125, 8, 'yes', '-', 5,
  'X_0(125) is neither hyperelliptic nor bielliptic; BNP prove every quadratic point maps to X_0^+(125)(Q), which has 6 points (Arul-Mueller), one a cusp, and list the 5 pullbacks in Table 7.1',
  BNP125),
 ('BNP24', 169, 8, 'yes', '-', 6,
  'X_0(169) is neither hyperelliptic nor bielliptic; BNP prove every quadratic point maps to X_0^+(169)(Q), which has 7 points (BDMTV19), one a cusp, and list the 6 pullbacks in Table 7.2',
  BNP169),
]
with open('levels.tsv', 'w', newline='') as f:
    f.write('\t'.join(['source', 'N', 'genus', 'finite', 'families', 'n_isolated', 'reason', 'ref']) + '\n')
    for r in lv:
        assert not any('\t' in str(x) for x in r)
        f.write('\t'.join(str(x) for x in r) + '\n')
# consistency: n_isolated = sum of multiplicities
for r in lv:
    s = sum(p[8] for p in rows if p[1] == r[1])
    assert s == r[5], (r[1], s, r[5])
print('ok', len(rows), 'rows')
