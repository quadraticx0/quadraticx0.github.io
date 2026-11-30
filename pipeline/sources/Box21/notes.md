# Box21: J. Box, Quadratic points on modular curves with infinite Mordell–Weil group

## Source

- Author: Josha Box (University of Warwick at the time).
- Title: *Quadratic points on modular curves with infinite Mordell–Weil group*.
- Journal: Mathematics of Computation **90** (2021), no. 327, pp. 321–343. DOI
  [10.1090/mcom/3547](https://doi.org/10.1090/mcom/3547), published online 13 August 2020.
- arXiv: [1906.05206](https://arxiv.org/abs/1906.05206) [math.NT]. v1 12 Jun 2019, v2 17 Jul 2019,
  v3 3 Feb 2020 (latest).
- Companion code: <https://github.com/joshabox/quadraticpoints>, cloned at commit
  `8410344e80a01fddb3176a9eb69764040d01fa3a` (24 Jan 2021) into `github_src/quadraticpoints/`.

How these data were verified:
- Title, author, versions and dates: the arXiv abstract page (`abs_page.html`) and the arXiv API.
  The arXiv page has no journal reference.
- Journal, volume, issue, pages, DOI and online date: the Crossref record of DOI 10.1090/mcom/3547.
  The AMS journal page returned a Cloudflare challenge, so I could **not** see the published
  version. The tables were extracted from arXiv v3 and could not be compared with the printed
  journal version.

## What was extracted, and how

- LaTeX source of arXiv v3 (`curl -sL https://arxiv.org/e-print/1906.05206v3`), unpacked into
  `arxiv_src/x/`: `Quad_pts_v3.tex`, `Quad_pts_v3.bbl` and the compiled `Quadratic_points_v3.pdf`.
  I used the PDF only for the numbering of sections and results (§4.1 = X_0(43), §4.2 = 53,
  §4.3 = 61, §4.4 = 57, §4.5 = 65, §4.6 = 67, §4.7 = 73, §5 = X_0(37); Theorem 1.1 is the main
  theorem; Propositions 5.3 and 5.4 are about X_0(37)). The tables in §4 have no captions and
  no numbers, so `ref` gives the section.
- `extract_box.py` parses the four tables (43, 57, 67, 73) and the printed models straight from
  the LaTeX. It uses an `ast`-restricted evaluator and exact arithmetic in Q(θ), θ² = d. It writes
  `tables_raw.tsv` and the integer-only Magma data file `points_paper.m`. It also tests every
  printed point on the printed model (output in `extract_box.out`).
- `check_level.m` (Magma V2.30-1, `nice -n 10 magma -b N:=.. n:=.. check_level.m`, logs in
  `logs/check_N.log`) does the following for each level:
  - It recomputes the canonical model and the j-map with Box's own `modeqns` (from
    Ozman–Siksek, in `github_src/quadraticpoints/ozmansiksek.m`). The arguments are n = 19 for 57,
    n = 13 for 65 and n = 1 otherwise, as in Box's files.
  - It checks that the printed equations generate the same ideal.
  - It computes the genus of every X_0(N)/w_d, as the dimension of the +1-eigenspace of w_d on
    S_2(Γ_0(N)).
  - For every table row it places the point on the model and recomputes j from the coordinates.
    It uses the j-map num/den, or the function field when the point is in the base locus of
    num/den. It then recomputes CM with `HasComplexMultiplication` and works out how each
    Atkin–Lehner involution acts: w_d(P) = P^σ, w_d(P) = P, or neither.
  - It does the same for the quadratic generator points named in the text of §4.1, 4.2, 4.3 and
    4.5, and for the corrected versions of the misprinted rows.
- `check_37.m` does X_0(37) (§5), following Box's `X037.m`. It computes the j-invariants of the
  points P_1 and R named in the text and the action of w_37 and of the hyperelliptic involution.
- `check_curves.m` gives the Cremona labels and ranks of the elliptic quotients. LMFDB labels come
  from `ec_curvedata` on devmirror.lmfdb.xyz.
- `make_tsv.py` writes `points.tsv`, `levels.tsv` and `not_isolated.tsv` from `tables_raw.tsv`
  and the logs.

## Conversions

In every table row θ² is squarefree (−131, −71, −23, −3, −2, 13, −7, −11, −43, −31, −19, −1, −127,
−67), so θ = √d. A printed j = (uθ + v)/w gives a = v/w and b = u/w directly. Every j recomputed
from the coordinates with the j-map agrees with these values (see the logs), with one exception:
X_0(57) P_2, whose printed j is wrong (Misprints, item 1). I give the j of the
point with the printed coordinates, and the conjugate point has the conjugate j.

## Which points are isolated (interpretation)

Box calls a quadratic point *exceptional* if it does not come from X_0(N)^+(Q) through
ρ: X_0(N) → X_0(N)^+ = X_0(N)/w_N, that is, if w_N(P) ≠ P^σ. His column "Q-curve" lists the
Atkin–Lehner involutions w_d with w_d(P) = P^σ. Apart from N = 37, every automorphism of these
curves is an Atkin–Lehner involution, so the brief's criterion applies as follows.

- **N = 37** (genus 2). rk J_0(37)(Q) = 1 (Prop. 5.3), so W_2 = Pic^2 and **no** quadratic point
  is isolated. The row in `points.tsv` has point "-". Box describes the infinitely many quadratic
  points in Prop. 5.4: the hyperelliptic fibres Q_x, x ∈ P^1(Q), and the points P_{a,b}. The
  hyperelliptic involution is not Atkin–Lehner, X_0(37)/w_37 = 37.a1 has rank 1, and
  X_0(37)/(i∘w_37) = 37.b2 (Cremona 37b1) has rank 0 and E(Q) ≅ Z/3. The only quadratic points
  the paper names explicitly are P_1 (Prop. 5.3) and R (last paragraph of §5). Both are in
  `not_isolated.tsv`. Their j-invariants are computed in `logs/check_37.log`, since the paper does
  not print the j of P_1.
- **N = 43, 53, 61** (prime). The only Atkin–Lehner involution is w_N, and X_0(N) is not
  hyperelliptic. X_0(N)/w_N is the rank-1 curve 43.a1, 53.a1 or 61.a1. So the isolated quadratic
  points are exactly the exceptional ones.
  - X_0(43): P_1, P_2 over Q(√−131) and P_3, P_4 over Q(√−71). In the table they all have
    Q-curve = NO, and Magma confirms w_43(P) ≠ P^σ for each of them. That gives 4 isolated points.
  - X_0(53) and X_0(61): Box states that there are no exceptional points, so there are 0 isolated
    points.
  - The rational point P_0 of X_0(43) (j = −884736000, CM −43) is a degree-1 point and is not
    listed.
- **N = 65** = 5·13. X_0(65)/w_65 = 65.a1 has rank 1. X_0(65)/w_5 and X_0(65)/w_13 have genus 3
  (computed), so they give no infinite family. Box states that every quadratic point comes from
  X_0(65)^+(Q) = (X_0(65)/w_65)(Q). So every quadratic point is a fibre of the rank-1 family, and
  there are 0 isolated points. (A pullback from X_0(65)/w_5 or X_0(65)/w_13 would also be a
  w_65-fibre, by Box's statement.)
- **N = 57**. Box proves that there are exactly twelve quadratic points (Thm 1.1 and §4.4), so all
  12 are isolated. The quotients X_0(57)/w_3, X_0(57)/w_19 and X_0(57)/w_57 have genus 2, 3 and 2
  (computed). The rank-1 quotient is X_0(57)/⟨w_3, w_19⟩ = 57.a1, but the map to it has degree 4.
  The generator point P of §4.4 is defined over the quartic field Q(α), α⁴ − α² + 1 = 0. It is not
  a quadratic point and is not listed.
- **N = 67, 73**. Box proves finiteness (Thm 1.1): X_0(N)^+ has genus 2 and rank 2, and its 10
  rational points are known by Balakrishnan–Best–Bianchi–Lawrence–Müller–Triantafillou–Vonk.
  - X_0(67): all 8 quadratic points are pullbacks from the finite set X_0(67)^+(Q) and are isolated.
    P_0 is a rational CM point (−67) and is not listed.
  - X_0(73): P_1 and P_2 are exceptional, and P_3–P_11 are pullbacks. All 11 are isolated.

Not isolated (`not_isolated.tsv`): the quadratic points named in the text that are not isolated.
- X_0(37): P_1 and R.
- The generator P of X_0(N)^+(Q) pulled back for N = 43, 53, 61, 65. Its j was computed from the
  coordinates, because the paper does not print it. They are fibres of the rank-1 elliptic
  quotient map, confirmed by w_N(P) = P^σ in Magma.

Atkin–Lehner evidence. For every row the note column gives Box's Q-curve column and the action of
every w_d recomputed in Magma. They agree everywhere. For X_0(57), P_7 and P_8 (CM −12 and −3) are
fixed by w_3 and sent to P^σ by w_19 and w_57, as the table's "w_19, w_57" implies.

## Misprints in arXiv v3

Every item was checked by computation (see the logs). The table misprints are the same in
arXiv v1, v2 and v3, which were downloaded and compared.

1. **X_0(57), P_2: the printed j-invariant is wrong.** This is the one error that changes an entry.
   - Printed: j = (402878θ + 2212325)/32 with θ² = −23.
   - This is not the j-invariant of any point of X_0(57) over Q(√−23): Φ_3(j, Y) and Φ_19(j, Y)
     have no root in Q(√−23) (`logs/check_57_isog.log`).
   - The point P_2 = ((θ−3)/2 : (θ+3)/2 : 1 : 1 : 0) lies in the base locus of the j-map's
     numerator and denominator. Evaluated through the function field, j(P_2) has minimal polynomial
     x² + (1008947/8)x + 7622111232 over Q (`logs/check_57P2.log`), i.e.
     j = (±201439√−23 − 1008947)/16.
   - Independently, w_3(P_1) = P_2 on Box's model (`logs/check_57_orbit.log`). Φ_3 shows that the
     unique 3-isogenous curve of E_{P_1} over Q(√−23) has j = (201439√−23 − 1008947)/16. That is
     the j of the point with the printed coordinates, and it has both a 3-isogeny and a 19-isogeny
     over Q(√−23).
   - The same check confirms the j-invariants of P_3 and P_4, since w_19(P_1) = P_4 and
     w_57(P_1) = P_3^σ.
   - `points.tsv` has the corrected value a = −1008947/16, b = 201439/16. The printed value
     differs from it only in the rational part (b agrees). Box's `X057.m` asserts no j-values for
     X_0(57), and the LMFDB (`modcurve_points`, X0(57)) repeats the printed wrong value
     1809447/32 + (201439/8)·(1+√−23)/2.
2. **X_0(73), P_10: printed θ² = −1, should be −3.**
   - The printed coordinates (−1 : (θ−3)/2 : −2 : 1 : 1) do not satisfy the model when θ² = −1,
     but they do when θ² = −3.
   - The point has j = −12288000 and CM discriminant −27, so it must be defined over Q(√−3).
   - Box's `X073.m` defines P10 over `QuadraticField(-3)`.
   - `points.tsv` has d = −3.
3. **X_0(73), P_8: second coordinate printed as (1/55)(−15θ − 51), should be (1/52)(−15θ − 51).**
   With 1/52 the point lies on the model, as in `X073.m`. The j-invariant (0) and the field are
   unaffected.
4. **§4.6: the model printed for X_0(67) is a copy of the X_0(57) model.** None of the X_0(67)
   points satisfies it. The correct canonical model (from `modeqns(67,1)`, Box's own code, on
   which all of P_0, …, P_8 lie) is
   ```
   x0*x2 - x1^2 - x1*x3 + 2*x1*x4 - 2*x2^2 + 2*x2*x3 - x3^2 + x3*x4 - x4^2 = 0,
   x0*x3 - x1*x2 - x1*x3 - 3*x2^2 + 8*x2*x3 - x2*x4 - 2*x3*x4 + x4^2 = 0,
   x0*x4 - 4*x1*x3 + x1*x4 - 4*x2^2 + 9*x2*x3 - 2*x2*x4 - x3^2 + x3*x4 = 0.
   ```
5. **§4.2: the printed model of X_0(53) (v3 only) is wrong.**
   - In the cubic, 49x_3³ should be 40x_3³. In the quadric, x_0x_2 should be 3x_0x_2.
   - v3 cleared the denominators of the correct v1/v2 model incorrectly.
   - With the corrections, the cusps and the generator P lie on it and it agrees with
     `modeqns(53,1)`. The printed v3 model does not contain the cusp (1:1:1:1).
   - This does not affect any point.
6. Small typos that change nothing:
   - §4.1, table, P_0: printed with 4 coordinates (0 : 4/5 : 2/5 : 1) on a plane quartic. The
     correct point is (4/5 : 2/5 : 1), as in the commented-out text and `X043.m`. It is a rational
     point and is not listed.
   - §4.3: D_1 = [P + P̄ − (1:1:1:1) − (1:0:1:1)]. The point (1:1:1:1) is not on the X_0(61)
     model; this should be the cusp (1:0:0:0).
   - §4.2: "(0, ⅙(...) : 1 : 1)" has a comma instead of a colon.
   - §4.5: "(1:0:0:0:)".
   - §5, Prop. 5.3: "−∞−∞_−" with a missing subscript.

All other printed models (43, 57, 61, 65, 73) generate the same ideal as `modeqns`. All other
printed j-invariants and CM discriminants agree with the values recomputed from the coordinates.
The checks use num/den, or the function field for the base-locus points 57 P_7, 73 P_2, 73 P_9
and 73 P_10; for these the minimal polynomials agree. The Q-curve column agrees with the computed
Atkin–Lehner action in every row.

## Genera

The genus formula (`common.genus_X0`) gives 37: 2, 43: 3, 53: 4, 61: 4, 57: 5, 65: 5, 67: 5,
73: 5. This agrees with Box's table in §1 and with `Genus(X)` of the computed canonical models.
X_0(37) is the hyperelliptic sextic of `SmallModularCurve(37)`.

Genera of the Atkin–Lehner quotients, computed as the dimension of the +1-eigenspace of w_d on
S_2(Γ_0(N)):

| N | quotients |
|---|---|
| 43 | X_0(43)/w_43: 1 |
| 53 | X_0(53)/w_53: 1 |
| 61 | X_0(61)/w_61: 1 |
| 57 | X_0(57)/w_3: 2, X_0(57)/w_19: 3, X_0(57)/w_57: 2 |
| 65 | X_0(65)/w_5: 3, X_0(65)/w_13: 3, X_0(65)/w_65: 1 |
| 67 | X_0(67)/w_67: 2 |
| 73 | X_0(73)/w_73: 2 |

Elliptic quotients (`logs/check_curves.log`, Magma `Rank` proved; LMFDB labels from
`ec_curvedata`):

| quotient | Cremona | LMFDB | rank |
|---|---|---|---|
| X_0(37)/w_37 | 37a1 | 37.a1 | 1 |
| X_0(37)/(i∘w_37) | 37b1 | 37.b2 | 0, with E(Q) ≅ Z/3 |
| X_0(43)/w_43 | 43a1 | 43.a1 | 1 |
| X_0(53)/w_53 | 53a1 | 53.a1 | 1 |
| X_0(61)/w_61 | 61a1 | 61.a1 | 1 |
| X_0(57)/⟨w_3, w_19⟩ | 57a1 | 57.a1 | 1 |
| X_0(65)/w_65 | 65a1 | 65.a1 | 1 |

Box's model y² + xy = x³ + 6x² + 11x + 6 for X_0(61)/w_61 is not minimal; it is 61a1.

## Cross-check with the LMFDB

`modcurve_points` on devmirror.lmfdb.xyz, degree 2, non-cuspidal (`lmfdb_box_levels.txt`):
- X0(43): the j-invariants of P_1 and P_2 agree. P_3 and P_4 each appear twice (both conjugates).
  The CM pullback points are listed too.
- X0(57): one row per distinct j, 10 rows for 12 points. They agree with Box's printed values,
  including the wrong j of P_2 (item 1 above).
- X0(67): the 8 j's agree.
- X0(73) and X0(65): no rows.
- X0(53) and X0(61): only a few CM pullback points.
The LMFDB is therefore not an independent source for these tables.

## X_0(37) (§5): computed data (`logs/check_37.log`)

- Model: y² = x⁶ + 8x⁵ − 20x⁴ + 28x³ − 24x² + 12x − 4, the same as printed. w_37: (x:y:z) ↦ (x:y:x−z).
- P_1 = ((1+√−3)/2 : −1 : 1): j = −12288000 (CM −27). The paper does not print this j.
  w_37(P_1) = P_1^σ and i(P_1) ≠ P_1^σ. So P_1 is a fibre of X_0(37) → 37.a1 and not of the
  hyperelliptic map.
- R = (2 : 2√37 : 1): j = 3260047059360000√37 + 19830091900536000, as printed (CM −148).
  w_37(R) = R and i(R) = R^σ, so R is a hyperelliptic fibre (x = 2).
- Neither point is isolated: J_0(37)(Q) has rank 1, so W_2 = Pic^2.

## Files

- `arxiv_src/x/`: arXiv v3 source and PDF. `arxiv_src/v1`, `arxiv_src/v2`: earlier versions, used
  only to date the misprints. `abs_page.html`: arXiv abstract page.
- `github_src/quadraticpoints/`: Box's code (commit 8410344e).
- `extract_box.py` → `tables_raw.tsv`, `points_paper.m`, `extract_box.out`.
- `check_level.m` → `logs/check_{43,53,57,61,65,67,73}.log`. On the loaded machine, `modeqns` took
  2 min (43), 5 min (53), 6 min (61), 10 min (67), 17 min (73) and seconds for 57 and 65.
- `check_57P2.m`, `check_57_isog.m`, `check_57_orbit.m` → the X_0(57) P_2 correction.
- `check_37.m`, `check_curves.m` → X_0(37), and the labels and ranks of the quotients.
- `lmfdb_box_levels.txt`: the LMFDB rows used in the cross-check.
- `make_tsv.py` → `points.tsv`, `levels.tsv`, `not_isolated.tsv`.

The heavy recheck (counting all points above each (K, j) on a model of X_0(N)) was not done here.
