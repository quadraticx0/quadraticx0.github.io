# MISC staging: X_0(77), X_0(91), X_0(125), X_0(169)

Extracted 2026-11-29. Source keys: `Bal21` (N = 77), `Vuk22` (N = 91), `BNP24` (N = 125, 169).
These are the levels listed in Adžaga et al., Math. Comp. 93 (2024), Section 3.1 ("the case N=77 was
solved in [balcik], N=91 in [Vux91] and the cases N=125 and 169 in [BPN]"). I checked that line in the
local arXiv source of that paper, `~/Documents/Codex/2026-11-03/.../math-comp-44/arxiv-source/quad_points.tex`, line 511.

Summary:

| N | source | genus | quadratic points (closed) | all isolated? | listed in source? |
|---|---|---|---|---|---|
| 77 | Bal21 | 7 | 4 (all CM) | yes (finitely many) | yes, all 4 |
| 91 | Vuk22 | 7 | 9 (7 CM, 2 non-CM) | yes (finitely many) | **only 1 of 9** (see below) |
| 125 | BNP24 | 8 | 5 (4 CM, 1 non-CM) | yes (finitely many) | yes, all 5 |
| 169 | BNP24 | 8 | 6 (all CM) | yes (finitely many) | yes, all 6 |

None of the four curves is hyperelliptic or bielliptic, so each has only finitely many quadratic points
(Harris–Silverman, Bars), and by the lemma on the about page every quadratic point is isolated.
`not_isolated.tsv` is therefore empty (header only). Each source also says this itself: Balçık, Sec. 1
("the set of quadratic points on X_0(77) is finite"); BNP, Thm 1.5 ("all finitely many quadratic
points"); Vukorepa determines the 9 points.

## 1. Bibliographic data

**Bal21.** Irmak Balçık, *Growth of odd torsion over imaginary quadratic fields of class number 1*,
arXiv:2111.11399 [math.NT]. v1 is dated 22 Nov 2021, and v2 is dated 25 Jan 2022 (comment: "Magma computations added,
minor fixes"). I verified this on the arXiv abstract page (`abs_2111.11399.html`).
**Not published as far as I can tell.** The arXiv page has no journal-ref. zbMATH Open, queried
2026-11-29, lists it as "Preprint, arXiv:2111.11399 [math.NT] (2021)". A Crossref title search finds
no journal version. The author's companion paper arXiv:2111.11395 (*Non-cyclic torsion of elliptic
curves over imaginary quadratic fields of class number 1*) was published in Int. J. Number Theory 20
(2024), no. 10, 2641–2661, doi:10.1142/S1793042124501264. That paper deals with E(K)[2] ≅ (Z/2)^2 and,
judging from its abstract, does not contain the X_0(77) result. I did not read its full text, so
this is UNVERIFIED.
Code: https://github.com/irmak-balcik/X077 (commit a0af423; `code_bal/x077.m`).

**Vuk22.** Borna Vukorepa, *Isogenies over quadratic fields of elliptic curves with rational
j-invariant*, arXiv:2203.10672 [math.NT]. There is only one version, v1, dated 20 Mar 2022. I verified this on the arXiv
abstract page (`abs_2203.10672.html`). **Not published as far as I can tell.** There is no journal-ref
on arXiv. zbMATH Open (2026-11-29) lists it as "Preprint, arXiv:2203.10672 (2022)". Crossref finds
no journal version. BNP (2024) also cites it as a preprint.
Code: https://github.com/brutalni-vux/IsogeniesQuadratic (commit 4e21623, folder `N=91`). I saved
`code_vuk/X_0(91).m` and `code_vuk/Output_X_0(91).m`.

**BNP24.** Barinder S. Banwait, Filip Najman, Oana Padurariu, *Cyclic isogenies of elliptic curves
over fixed quadratic fields*, Math. Comp. 93 (2024), no. 346, 841–862, doi:10.1090/mcom/3894
(published online 30 Aug 2023); arXiv:2206.08891. The versions are v1 (17 Jun 2022), v2 (3 Nov 2022) and
v3 (20 Feb 2026, "22 pages, final version"). I verified the journal-ref on the arXiv abstract page and
the volume, issue, pages, DOI and online date with Crossref (api.crossref.org/works/10.1090/mcom/3894).
The journal page itself (ams.org) returns HTTP 403, so **I could not see the published version**. The
homepage list (`~/homepage/public_html/publications.html`) gives the title as "...over a fixed
quadratic field", but Crossref and arXiv have "...over fixed quadratic fields".

Further references used for the N = 91 rows (not sources in the sense of the site):
- S. D. Galbraith, *Rational points on X_0^+(N) and quadratic Q-curves*, J. Théor. Nombres Bordeaux
  14 (2002), no. 1, 205–219, doi:10.5802/jtnb.354. The open-access PDF is in `ref_gal02/gal02.pdf`.
  Sec. 9 covers N = 91 and Sec. 10 covers N = 125.
- J. Balakrishnan, A. Besser, F. Bianchi, J. S. Müller, *Explicit quadratic Chabauty over number
  fields*, Israel J. Math. 243 (2021), 185–232 ([bal21] in Vukorepa). Example 7.1 gives
  X_0(91)^+(Q). I checked it in the arXiv source 1910.04653v2 (`ref_1910.04653/`).
- V. Arul, J. S. Müller, *Rational points on X_0^+(125)*, arXiv:2205.14744. I used the revised source of
  Dec 2022, `ref_2205.14744/`. BNP cites this paper for #X_0^+(125)(Q) = 6.

## 2. Versions extracted and comparison

- Bal21: arXiv **v2** LaTeX (`src_2111.11399/`). I compared it with v1 (`src_2111.11399_v1/`). The table of
  quadratic points is identical (v1 used parentheses where v2 uses brackets).
- Vuk22: arXiv **v1** (`src_2203.10672/`). This is the only version.
- BNP24: arXiv **v3** (`src_2206.08891/`). I compared it with v2 (`src_2206.08891_v2/`). Tables 7.1/7.2 are
  identical up to notation (v2 writes `1/2w`, v3 writes `w/2`). **The j-invariant j_509 differs.** See §5.
  v3 contains the text added in the Math. Comp. revision (e.g. "Contribution to computational
  methodology"), so it is presumably the published text. I did not check this against the journal (no
  access).

To get the numbering I compiled the three sources with tectonic. BNP was compiled without its
bibliography, because BibTeX hangs on its .bib file. All `ref` entries cite the arXiv numbering:
- Bal21 v2: Theorem 3.2 says that there are no exceptional quadratic points. Table 4 lists X_0(77)^+(Q).
  The table of quadratic points has no number or caption; it sits in the "Magma Output" part at the
  end of Section 3.
- Vuk22 v1: Section 13 ("Isogenies of degree 91 over quadratic fields"). §13.4 counts the points, §13.5
  states the result, and §13.6 gives the model, cusps and the point P.
- BNP24 v3: Theorem 1.5. Table 7.1 is X_0(125) and Table 7.2 is X_0(169), both in Section 7. j_509 is printed in Section 1,
  right after Theorem 1.5.

## 3. Extraction method

The tables are small, so I copied them by hand from the LaTeX (`points.tsv` is written by
`write_tsv.py`). Then I checked the result mechanically:
- `make_model_checks.py` → `model_checks.m` → `model_checks.log`. The script converts the models
  printed in the sources from LaTeX to Magma by regex. It plugs every printed point, with its printed
  field, into the printed model of the same paper. It also checks that the printed cusps lie on the
  models and that the models are curves. **All points lie on their models.** For N = 91, the point P is
  also fixed by w_91 = diag(1,1,1,1,1,-1,-1) and is not rational.
- `make_verify_rows.py` → `verify_rows.m` → `verify_rows.log`. This runs on `points.tsv` itself. For each CM
  row, HasComplexMultiplication(j) returns the discriminant in the `cm` column. For the row with j in
  Q(√13), j is a root of H_{-91}. For each non-CM row, j is not integral, so it is not CM, and there is a
  chain of K-rational isogenies of prime degree from E to E^σ: 7 then 13 for N = 91, and 5, 5, 5
  without backtracking for N = 125. That chain gives a K-rational cyclic N-isogeny E → E^σ, which is
  the point P with w_N(P) = P^σ. **All 21 rows pass.**
- `jchecks.m` → `jchecks.log`. This checks the CM discriminants, computes the roots of H_{-91}, and runs
  the j_509 test for both printed signs. It also runs the Arul–Müller values of the 91 j-invariants,
  which fail (see §5).
- `jdebug91.m`, `jdebug91b.m`, `jcheck91_corrected.m` (each with a `.log`). These are the diagnosis of
  the 91 j-invariants. Galbraith's values pass.
- LMFDB: the public mirror has no low-degree points for these four levels (`lmfdb_points2.py`,
  `lmfdb_points.out`; `lmfdb_points3.py` lists the levels it covers). So I made no LMFDB comparison.

All Magma runs used V2.30-1 under `nice -n 10`, one at a time, each under a few minutes. I did not
attempt the heavy fibre-count recheck.

## 4. Interpretation and conversions, level by level

### N = 77 (Bal21)
- The column "w^2" is d. All j are rational, and the CM column is as printed (all confirmed).
- The text says "X_0(77)^+ has precisely six rational points and so ... X_0(77) has precisely six pairs
  of quadratic points", but the table has 4 rows. **This is not a missing row.** 2 of the 6 rational
  points of X_0(77)^+ (Table 4) are images of the 4 rational cusps. The paper itself shows
  ρ^*((1,-1,0)) = two cusps (the divisor D_1 in "Magma Output"). So there are 4 quadratic points.
  The count matches CM theory: 7 and 11 split in Q(√-19), giving 2 closed points; 7 ramifies and 11 splits in
  Q(√-7) for the orders of discriminant -7 and -28, giving 1 closed point each. No other class-number-one
  discriminant fits. Arul–Müller and Galbraith say X_0^+(N) has no exceptional points for composite
  N ≠ 91, 125 of genus 2, and X_0^+(77) has genus 2.
- The code `x077.m` swaps the names P1 and P2 relative to the paper. It does not matter for the site.
- LaTeX typo in the model: in equation 7, `54x7^2` should be `54x_7^2`. It is harmless.

### N = 91 (Vuk22): read this before marking the level complete
- **What the source proves** (§13.4–13.5): every quadratic point on X_0(91) is either the pair of
  conjugate CM points P, P^σ fixed by w_91, or a pullback of a rational point of X_0(91)^+. The source
  says there are "8 more Galois-conjugate pairs of quadratic points" from "the 10 known rational points
  on X_0(91)^+". Completeness of X_0(91)^+(Q) is taken from [bal21, Example 7.1] = BBBM21. Note an
  internal inconsistency: §13.4 says "we conjecture that there are no other rational points on
  X_0(91)^+, we will not prove that here", but §13.5 then cites BBBM21 for their determination. I checked
  BBBM21 Ex. 7.1 (arXiv source 1910.04653v2, lines 1590ff). It gives X_0(91)^+(Q) =
  {∞±, (±1,±4), (±1/3,±28/27)} on y^2 = x^6 − 3x^4 + 19x^2 − 1, which is 10 points. Arul–Müller (§3) also
  state #X_0^+(91)(Q) = 10. The code output (`code_vuk/Output_X_0(91).m`) confirms the bookkeeping: it
  finds 19 rational effective degree-2 divisors. 10 are pullbacks: 2 pairs of cusps and the 8 quadratic
  points. 9 are not pullbacks: 8 sums of cusps and P. So the source determines **all** quadratic
  points, 1 + 8 = 9.
- **What the source prints**: only P, as coordinates with α = (17+5√13)/18, called "CM points". The
  source prints neither the j-invariant nor the discriminant of P, and it does not list the 8
  pullbacks at all, not even their fields or j-invariants. Neither does its code.
- **How I filled them in:**
  - P: the points fixed by w_91 have CM by the order of discriminant −91 (h = 2, j ∈ Q(√13)) or −364
    (h = 6). Riemann–Hurwitz gives 2·7−2 = 2·(2·2−2) + 8 fixed points, and 8 = h(−91) + h(−364). Only
    −91 is possible over Q(√13). So j(P) = −5179536506880 ± 1436544958464√13, a root of
    H_{−91} = x^2 + 10359073013760x − 3845689020776448 (Magma). Galbraith (p. 216) says the Heegner
    point of discriminant −91 is *not* a rational point of X_0^+(91). That agrees: P is fixed by w_91 and
    is not a pullback.
  - The 8 pullbacks come from Galbraith 2002, Sec. 9, page 216, whose table identifies all 10
    points of X_0^+(91)(Q): 2 cusps, D = −12 (2 points), D = −27 (2), D = −3 (2), and 2 exceptional
    points (3,7) and (3/2,7/8). The CM ones pull back to quadratic points over Q(√−3), because 7 and 13
    split in Q(√−3). Each order gives 4 K-points, which form 2 closed points. That is why the rows
    `pullback(D=-3)`, `pullback(D=-12)` and `pullback(D=-27)` each have multiplicity 2. The exceptional
    ones are quadratic Q-curves over Q(√−87) (Galbraith writes √(−3·29)).
  - The row names (`pullback(...)`) are mine. The source has no names for these points.
- **Recommendation for the recheck:** the fibre counts should give exactly 2, 2, 2 (Q(√−3); j = 0, 54000,
  −12288000), 1, 1 (Q(√−87); j_1, j_2) and 1 (Q(√13); j(P)). That is 9 in total, which equals the number
  of quadratic points proved by the source. So the list is then complete. Whether a level whose points
  are mostly not printed in its own source may be marked complete is your decision. The `ref` and
  `note` columns say "NOT LISTED IN THE SOURCE" for these 8 rows.
- Note: `pipeline/magma/fibre_counts.m` parses a and b with StringToInteger. The rows for 91
  (j_1, j_2) and 125 (j_509) have non-integral rational a, b, so the groups files need fractions or
  an adjusted parser.

### N = 125, 169 (BNP24)
- d is the "d" column, with w = √d. All CM discriminants are as printed (all confirmed).
- BNP prove that every quadratic point maps to a rational point of X_0^+(N), or is a pair of
  w_N-fixed points. Fixed points would have CM by discriminant −500 (h = 10) or −676 (h = 6), so they
  cannot be quadratic. Then #X_0^+(125)(Q) = 6, with 1 cusp (Arul–Müller, Prop. 1.2), and
  #X_0^+(169)(Q) = 7, with 1 cusp (BDMTV19). That gives 5 and 6 points, exactly the rows of Tables 7.1 and 7.2. The
  CM content agrees with Arul–Müller Prop. 1.2 for 125 (D = −19, −16, −11, −4 and one exceptional
  point) and with CM theory for 169 (13 splits in Q(i), Q(√−3), Q(√−43) and in no other class-number-one
  field).
- P_2 on X_0(125): j = j_509 = (−2140988208276499951039156514868631437312 ± 94897633897841092841200334676012564480√509)/11^5,
  as printed in v3, with 161051 = 11^5 written as the denominator of a and b. I took the + sign
  for b. The fraction is already reduced, since 11 does not divide either numerator.

## 5. Suspected misprints (with evidence)

1. **BNP, arXiv v2, j_509.** v2 prints the rational part as **+**2140988208276499951039156514868631437312/11^5.
   v3 prints **−**. The v3 value is right: there is a non-backtracking chain of three K-rational
   5-isogenies from E to E^σ over Q(√509). With the v2 value E has **no** K-rational 5-isogeny at all
   (`jchecks.log`). Galbraith (2002, p. 218) and Arul–Müller (Prop. 1.2) also print −. The published
   version presumably has −, since v3 is the final version with the journal revisions, but this is
   UNVERIFIED (no access).
2. **BNP, Sec. 1**: "a point on X_0(125) defined over Q(√509) which is not CM and which appears not to
   have been previously known". The same j is in Galbraith 2002, Sec. 10, as Arul–Müller also note. This
   is a priority remark, not a data error.
3. **Arul–Müller, arXiv:2205.14744 (Dec 2022 source), Thm 1.3.** This paper is not one of the sources, but
   whoever copies the 91 j-invariants from it gets them wrong:
   - j_1: they print 2^14 j = −270483906936119**1**15236875 ± ...√−87, with an extra digit. Galbraith prints
     −27048390693611915236875. The latter agrees with Galbraith's norm factorisation
     N(j_1) = 2^−20·3^2·5^6·7^5·17^3·199^3·55326353^3: solving that equation for the rational part gives
     exactly 27048390693611915236875. With the extra digit, Φ_7(j, X) is irreducible over Q(√−87).
   - j_2: they print 2^92 j = **−**8366877442964720618049886816125 ± ...; Galbraith prints **+**. Only the +
     value has a K-rational 7-isogeny and 13-isogeny to its conjugate (`jdebug91b.log`).
   - The √−87 coefficients agree with Galbraith's factorisations of the "Coefficient" (both checked).
4. Bal21: the "six pairs of quadratic points" sentence (see §4) and the `x7^2` LaTeX typo. Neither
   affects the data.
5. Vuk22: I found no misprint in the printed data. P and the 4 cusps lie on the printed model.

## 6. Genera

genus_X0 from `pipeline/common.py` gives 77 → 7, 91 → 7, 125 → 8, 169 → 8. These agree with the sources
(Balçık: "Genus of X_0(77): 7"; Vukorepa: "Genus of X_0(91): 7"; BNP: "Genus of X_0(125): 8",
"Genus of X_0(169): 8"). I did not compute the genera of the printed models in Magma; the job was too slow on
the loaded machine. I only checked that each model is 1-dimensional and contains the printed cusps
and points.

## 7. Files

- `points.tsv`, `levels.tsv`, `not_isolated.tsv` (header only): the deliverables. `write_tsv.py`
  writes them.
- `src_*`: arXiv e-prints, treated as data. `ref_*`: reference papers (Galbraith PDF, BBBM21 and
  Arul–Müller sources). `code_bal/`, `code_vuk/`: the sources' code. `abs_*.html`: arXiv abstract
  pages.
- Check scripts and logs: `make_model_checks.py`, `model_checks.m/.log`, `make_verify_rows.py`,
  `verify_rows.m/.log`, `jchecks.m/.log`, `jdebug91.m/.log`, `jdebug91b.m/.log`,
  `jcheck91_corrected.m/.log`, `lmfdb_points2.py`, `lmfdb_points3.py`, `lmfdb_points.out`.
