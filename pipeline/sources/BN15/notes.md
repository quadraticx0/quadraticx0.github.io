# BN15: Bruin–Najman, hyperelliptic X_0(n) with rank-0 Jacobian

## Source

P. Bruin and F. Najman, *Hyperelliptic modular curves X_0(n) and isogenies of elliptic curves over
quadratic fields*, LMS Journal of Computation and Mathematics **18** (2015), no. 1, 578–602.
DOI [10.1112/S1461157015000157](https://doi.org/10.1112/S1461157015000157) (received 7 July 2014, revised
10 March 2015, published online 1 August 2015). arXiv:[1406.0655](https://arxiv.org/abs/1406.0655) [math.NT].

How the data were verified:
- arXiv: from the arXiv API entry and the abstract page (2026-11-29). There are seven versions: v1 3 Jun 2014,
  v2 26 Jun 2014, v3 14 Apr 2016, v4 26 Jun 2016, v5 19 Sep 2016, v6 25 Aug 2019, v7 24 Mar 2022. The arXiv
  comment on v7 reads: "published version displays a wrong equation of X_0(26), has a few missing exceptional
  points on X_0(n) for n=22,26 and 46, three points too many on X_0(23), and a typo in a point for X_0(29).
  Magma code is included". The journal reference and DOI on arXiv agree with the journal data.
- Journal: from the Cambridge Core article page (citation meta tags: volume 18, issue 1, pages 578–602,
  online date 2015/08/01) and from the published PDF, which is open access. I read the PDF with
  `pdftotext -layout`; Section 6 (the tables) is saved as `published_section6_pdftotext.txt`.

## Version extracted

The tables come from the LaTeX source of **arXiv v7** (24 Mar 2022), which is the corrected version. It is in
`arxiv_src_v7/`. I also downloaded v1–v6 (`arxiv_src_v1/` … `arxiv_src_v6/`) and compared their tables with
v7 and with the published PDF. The tables of the published version have the same content as those of arXiv v1 and v2 (I compared them). Table
numbers (Table 1 = X_0(22), …, Table 18 = X_0(71), in the order of n) and theorem numbers (Proposition 3:
J_0(n)(Q) = C_J; Remarks 17, 18, 19 after the tables of 22, 30, 39) are the same in the published version and
in v7.

When the corrections entered the arXiv versions:

| change | version |
|---|---|
| X_0(26) model corrected (v1–v2 and the published version print the X_0(23) model) | v3 |
| three CM points with rational x removed from X_0(23) (published P_5, P_6, P_9) | v4 |
| genus of X_0(22) corrected from 3 to 2 | v5 |
| X_0(22) P_13–P_16 (Q(√−2)), X_0(26) P_11–P_12 (Q(i)), X_0(46) P_1–P_2 (Q(√−7)) added; Remark 17 corrected | v6 |
| X_0(29) P_2: y = w − 1 corrected to y = −1 | v7 |

"Magma code is included": the v7 source has only the tex file. The code (`magma_code.txt`, with the function
`Quadpts(n)`) is in the v6 source tarball and is kept in `arxiv_src_v6/`.

## What the tables contain, and why they give exactly the isolated points

BN15 call a quadratic point **exceptional** if it is not in φ^{-1}{0}(Q), where
φ: X^{(2)} → J, D ↦ [D − C − ι(C)]. Equivalently, it is not a fibre of the hyperelliptic map x, which on the
printed model y² + h(x)y = f(x) means that x is irrational. The tables list "Exceptional conjugacy classes of
points", one row for each closed point. The rows include the CM points and the pullbacks of rational points on
other Atkin–Lehner quotients, so the paper does not leave any of them out (checked independently below).

All 18 levels n ∈ {22, 23, 26, 28, 29, 30, 31, 33, 35, 39, 40, 41, 46, 47, 48, 50, 59, 71} have genus ≥ 2,
are hyperelliptic, and have J_0(n)(Q) finite (BN15 §2 and Proposition 3). Because rk J_0(n)(Q) = 0, no quadratic
point is AV-parametrized and no degree-2 map to a positive-rank elliptic curve exists. The only degree-2 map to
P^1 is the hyperelliptic one. So **isolated = exceptional** on all these levels. Each level has an infinite
family (the hyperelliptic fibres), so finite = no. The hyperelliptic involution is w_d as printed in each table,
except for 40 and 48, where it is not Atkin–Lehner (Ogg).

## How I extracted

1. `parse_bn15.py` parses the 18 tables of the v7 tex into `raw_tables.tsv` (coordinates as printed and in
   Magma syntax) and `models.tsv`, and writes `jcheck.m`.
2. The tables give **coordinates on a model, not j-invariants**. `jcheck.m` (log `jcheck.log`) does three
   things. It checks that the printed model is exactly `SmallModularCurve(N)` of Magma V2.30-1: this holds for
   all N except 48, see below. It checks that every printed point lies on the model, which holds for all 93
   rows other than N = 48. Then it computes `j := jInvariant(P, N)` and the CM discriminant with
   `HasComplexMultiplication(EllipticCurveWithjInvariant(j))`. The j-column of points.tsv is therefore
   **computed**, not printed. It is the j of the printed point P, in the basis 1, √d (`Eltseq(j)` in
   `QuadraticField(d)`). Every computed CM discriminant equals the printed CM entry. Every non-CM row gives a
   j that is not CM.
3. Independent recomputation of the whole list: `recompute_exceptional.m` (logs in `recompute_logs/N.log`).
   For each N:
   - it takes the rational points of the model, and asserts that they are exactly the rational cusps
     (`CuspPlaces`);
   - it builds the subgroup C_J of J generated by their differences, by closure under Jacobian arithmetic;
   - for every nonzero class it computes the Riemann–Roch space of D_∞ + (class), where D_∞ is the polar
     divisor of x;
   - it decomposes the unique effective divisor and records the degree-2 places.

   This is BN15's method, done again with function-field divisors instead of their Mumford-polynomial code.
   |C_J| equals the paper's |J_0(N)(Q)| for every N (25, 11, 21, 36, 7, 192, 5, 100, 48, 56, 144, 10, 242, 23,
   128, 15, 29, 35). The quadratic points found are **exactly** the rows of the v7 tables, including the rows
   added in v6, with exact coordinates up to Galois conjugation (`build_outputs.py` checks this). This rests on
   BN15's Proposition 3, J_0(n)(Q) = C_J (and rank 0), which I did not recheck.
4. `alcheck.m` (`make_alcheck.py`, log `alcheck.log`) tests, for every point and every Atkin–Lehner w_d, whether
   w_d(P) = P^σ, i.e. whether the point is a pullback from X_0(N)/w_d. These are informative notes only, because
   all such quotients have finitely many rational points (J_0(N)(Q) is finite). They confirm BN15 Remark 17 in
   its v6/v7 form (X_0(22) P_7, P_8 come from X_0(22)/w_2), Remark 18 (X_0(30) P_3–P_6 from X_0(30)/w_6) and
   Remark 19 (X_0(39) P_3, P_4 from X_0(39)/w_3).
5. `extra_checks.m` (log `extra_checks.log`) checks the following:
   - the published X_0(23) extra points;
   - the X_0(29) misprint;
   - the X_0(39) reading below;
   - the X_0(26) model;
   - the X_0(48) division-polynomial check.

   `chk48b.m` (log `chk48b.log`) checks the X_0(48) cusps.
6. `build_outputs.py` writes points.tsv, levels.tsv and not_isolated.tsv from the logs.

Cross-check for N = 31: `93.m` of github.com/F-Najman/q100 uses exactly the coordinates of Table 7,
`[1/2*(w-1), -2]` and `[1/2*(w-1), 1/2*(w+7)]` over Q(√−3), on `SmallModularCurve(31)`. These are P_1 and P_2 of
points.tsv, with j = (108185457875 − 34268314375√−3)/2 and j = (−625 + 125√−3)/2, both non-CM.

## Interpretations and conversions

- **j-invariants are computed** from the printed coordinates with Magma's small-modular-curve j-map (see 2).
  The heavy fibre-count recheck on the canonical models will check them independently.
- **X_0(39) P_3**: the tex has `\frac 1 32(-21w + 7)`, which TeX would typeset as (1/3)·2(−21w+7). The
  published version prints 1/32. Only y = (1/32)(−21w+7) lies on the curve (`extra_checks.log`), so I used it.
- **X_0(48) model**: the printed model Y² = x⁸ + 14x⁴ + 1 is the simplified model of Magma's
  y² − (x⁴+1)y = 3x⁴, with Y = 2y − x⁴ − 1 (checked: 4f + h² = x⁸ + 14x⁴ + 1). The printed points (i, ±4) are
  therefore (i, 3) and (i, −1) on Magma's model. This does not depend on the choice of x: x⁸ + 14x⁴ + 1 is
  Klein's cube-vertex form, and any Q-rational change of x preserving it maps the non-rational pair of
  octahedron vertices {±i} to itself.
- **Point names** follow v7. X_0(23) is renumbered with respect to the published version: v7 P_5, P_6, P_7, P_8
  are published P_7, P_8, P_10, P_11. The `ref` column says so.
- **X_0(29) P_2**: the published version (and arXiv v1–v6) prints (w − 1, w − 1), which is not on the curve.
  v7's (w − 1, −1) is on it, so I used v7.

## Suspected misprints and errors

1. **X_0(48), Table 15 (published and all arXiv versions, including v7): the two "CM −16" points are cusps.**
   P_1 = (i, 4) and P_2 = (i, −4) are the two cusps of X_0(48) defined over Q(i), which have denominators 4
   and 12. Evidence:
   - (a) Magma's `CuspPlaces(SmallModularCurve(48), 48, 4)` and `(…, 12)` are exactly the places
     (i : 3 : 1) and (i : −1 : 1), i.e. the printed points (`chk48b.log`);
   - (b) `jInvariant` refuses both points with "p should not be a cusp";
   - (c) an independent check that does not use the modular-curve database: the 3-division polynomial of
     y² = x³ − 11x − 14 (j = 287496) is irreducible over Q(i), and twisting does not change this, so no
     elliptic curve with j = 287496 has a 3-isogeny over Q(i). Hence it has no 48-isogeny over Q(i);
   - (d) structurally, X_0(48) has 12 cusps: 8 rational and 4 over Q(i). On the printed model no Q(i)-point has
     rational x, because x⁸ + 14x⁴ + 1 > 0. So the two quadratic cusps must be exceptional, and the table lists
     exactly two exceptional points.

   The independent recomputation finds exactly these two exceptional quadratic points on X_0(48) and no others.
   Hence **X_0(48) has no non-cuspidal exceptional, hence no isolated, quadratic points**. points.tsv has a "−"
   row for 48, and the two points are in not_isolated.tsv as cusps. This error is *not* in the authors' list of
   corrections on arXiv. Since X_0(40) has only rational cusps, its two CM −16 points are genuine (j = 287496).
2. Published version only (all corrected on arXiv, see the version table):
   - the X_0(26) model is the X_0(23) model;
   - X_0(22) is given genus 3;
   - X_0(22) P_13–P_16, X_0(26) P_11–P_12 and X_0(46) P_1–P_2 are missing. The published Table 13 also gives an
     invalid argument that X_0(46) has no exceptional points;
   - X_0(23) lists three CM points with rational x: (0, (w+1)/2) and (2, (5w+11)/2) over Q(√−7) with
     CM −7 and −28, and (1, (w+3)/2) over Q(√−11) with CM −11. These are hyperelliptic fibres, so they are
     not exceptional and not isolated; they are listed in not_isolated.tsv;
   - the X_0(29) P_2 typo;
   - Remark 17 says that P_9, P_10 (over Q(√−47)) come from X_0(22)/w_2. alcheck shows that they do not; it is
     P_7 and P_8 (over Q(√33)), as v6/v7 say.

## Genera

From the v7 tables, all of which agree with `genus_X0` in `pipeline/common.py` and with `Genus(SmallModularCurve(N))`:
22: 2, 23: 2, 26: 2, 28: 2, 29: 2, 30: 3, 31: 2, 33: 3, 35: 3, 39: 3, 40: 3, 41: 3, 46: 5, 47: 4, 48: 3,
50: 2, 59: 5, 71: 6. The only misprint is the published (and arXiv v1–v4) "Genus: 3" for X_0(22).

## Result

| N | g | hyp. inv. | isolated quadratic points (fields) |
|---|---|---|---|
| 22 | 2 | w_11 | 16 (Q(√−7): 6, Q(√33): 2, Q(√−47): 4, Q(√−2): 4) |
| 23 | 2 | w_23 | 8 (Q(√−5), Q(√−7), Q(√−11), Q(√−15): 2 each) |
| 26 | 2 | w_26 | 12 (Q(√−3): 2, Q(√−11): 4, Q(√−23): 4, Q(i): 2) |
| 28 | 2 | w_7 | 17 (Q(√−3): 2, Q(√−7): 3, Q(√−23): 12) |
| 29 | 2 | w_29 | 4 (Q(i): 2, Q(√−7): 2) |
| 30 | 3 | w_15 | 6 (Q(√5): 2 CM, Q(√−7): 4) |
| 31 | 2 | w_31 | 2 (Q(√−3)) |
| 33 | 3 | w_11 | 11 (Q(√−2): 6, Q(√−7): 4, Q(√−11): 1) |
| 35 | 3 | w_35 | 1 (Q(√5), CM −35) |
| 39 | 3 | w_39 | 4 (Q(√−3): 2, Q(√−7): 2) |
| 40 | 3 | non-AL | 2 (Q(i), CM −16) |
| 41 | 3 | w_41 | 2 (Q(i)) |
| 46 | 5 | w_23 | 2 (Q(√−7), CM −7) |
| 47 | 4 | w_47 | 0 |
| 48 | 3 | non-AL | 0 (the 2 listed points are cusps) |
| 50 | 2 | w_50 | 6 (Q(i): 2, Q(√−7): 4) |
| 59 | 5 | w_59 | 0 |
| 71 | 6 | w_71 | 0 |

Total: 93 isolated quadratic points on 14 levels. Levels 47, 48, 59, 71 have none.

Not verified here: rk J_0(n)(Q) = 0 and J_0(n)(Q) = C_J (BN15 §2, Proposition 3); the recomputation in step 3
assumes them. Magma jobs were run one at a time with `nice -n 10`, and each finished in under a minute. One early run hit a runtime error (`jInvariant` at the X_0(48) cusps), then waited on stdin and was killed. All later runs use `< /dev/null`.
