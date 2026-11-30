# OS19: Ozman and Siksek, "Quadratic points on modular curves"

## Source

- E. Ozman and S. Siksek, *Quadratic points on modular curves*, Math. Comp. **88** (2019), no. 319,
  2461–2484. DOI [10.1090/mcom/3407](https://doi.org/10.1090/mcom/3407). Published electronically
  2018-12-28.
  These data come from the Crossref record of the DOI (api.crossref.org/works/10.1090/mcom/3407: title,
  authors Ekin Ozman and Samir Siksek, Mathematics of Computation, vol. 88, issue 319, pages 2461-2484). The AMS
  journal page and PDF (ams.org/journals/mcom/2019-88-319/S0025-5718-2018-03407-7/) return HTTP 403 to
  curl, and the headless browser timed out on them. **The published version was not seen.**
- arXiv:1806.08192 [math.NT]. v1 21 Jun 2018, v2 28 Jul 2018, v3 15 Aug 2018. These dates come from the arXiv
  abstract page and the export API. The arXiv page has no journal-ref. The v3 comment reads: "Some improvements and corrections
  suggested by the referee are incorporated. Magma programs used to generate the data are now available
  with this arXiv version".

**Extracted from arXiv v3** (15 Aug 2018, the latest version; source `quadraticpoints2.tex` plus
`Progs/modEqns.m`, `Progs/quadPts.m`), kept in `src_v3/`. v1 and v2 are in `src_v1/` and `src_v2/`. Apart from the
placement of the Atkin–Lehner labels in the diagrams of v3, the Tables sections of v1, v2 and v3 are
identical (`diff -w`). All the misprints below are therefore in every arXiv version. Whether the journal version
corrects them is UNVERIFIED.

Numbering (v3): Lemma 1.1 lists the levels, the "Main Theorem" in Section 1 is unnumbered, and the tables are
Tables 8.1–8.15 of Section 8 ("Tables"), in the order 34, 38, 42, 44, 45, 51, 52, 54, 55, 56, 63, 64, 72,
75, 81. The tables use `\numberwithin{table}{section}`. To confirm the numbering I compiled a scratch copy with tectonic,
after removing `MnSymbol` and the OT2 font declaration, which break under XeTeX. The published numbering may
differ (not seen).

## What the paper proves, and why every listed point is isolated

- Lemma 1.1: the values of N for which X_0(N) is non-hyperelliptic of genus 3, 4 or 5 and J_0(N)(Q) is finite are
  34, 45, 64 (g=3); 38, 44, 54, 81 (g=4); 42, 51, 52, 55, 56, 63, 72, 75 (g=5). The proof (Section 2) shows
  L(A,1)/Ω_A ≠ 0 for every simple factor A of J_0(N) and applies Kolyvagin–Logachev.
- Main Theorem: for these N, the quadratic points on X_0(N) are those given in the tables of
  Section 8. Section 7 (proof): the Mordell–Weil sieve, applied with the known set 𝒦 of degree 2 divisors
  (sums of two rational cusps, the quadratic cusps, and the quadratic points found by search), gives
  X_0(N)^(2)(Q) = 𝒦. For N = 42, 72 this needs an extra argument with a 2-dimensional Riemann–Roch space.
  The method computes **all** of X^(2)(Q). So the tables contain every non-cuspidal quadratic point, including CM points and
  points that are pullbacks of rational points on X_0(N)/w_d, and no further search is
  needed. Cusps are not listed. X_0(72) has no non-cuspidal quadratic points (Table 8.13).
- Isolation: X_0(N) is not hyperelliptic and J_0(N)(Q) is finite. So X^(2)(Q) → J_0(N)(Q), D ↦ [D − 2∞],
  is injective (as the paper notes in Section 1), and there are only finitely many quadratic points. By the lemma on the
  site's about page, every quadratic point is isolated. No point is excluded, so `not_isolated.tsv` has
  only a header.
- Bielliptic quotients: the paper does not discuss them. It cites Bars and Harris–Silverman only in the
  introduction. They cannot give infinite families, because every elliptic quotient X_0(N)/w_d is an
  isogeny factor of J_0(N), and J_0(N) has rank 0 (Lemma 1.1). The quotients are listed in the next section (al_quotients.m).

  `checks/al_quotients.m` (log `checks/logs/al_quotients.log`) computes the genus of every X_0(N)/w_d and, for the
  elliptic ones, the isogeny class, by matching a_p for p ∤ N against Cremona's database. All the curves have rank 0:

  | N | elliptic X_0(N)/w_d (isogeny class) | other w_d: genus of quotient |
  |---|---|---|
  | 34 | w_2: 17a, w_17: 34a, w_34: 17a | – |
  | 38 | w_19: 38b, w_38: 19a | w_2: 2 |
  | 42 | w_14: 21a | w_2: 3, w_3: 2, w_6: 2, w_7: 3, w_21: 2, w_42: 2 |
  | 44 | w_11: 44a, w_44: 11a | w_4: 2 |
  | 45 | w_5: 45a, w_9: 15a, w_45: 15a | – |
  | 51 | w_17: 51a, w_51: 17a | w_3: 3 |
  | 52 | none | w_4: 2, w_13: 3, w_52: 2 |
  | 54 | w_27: 54b, w_54: 27a | w_2: 2 |
  | 55 | w_11: 55a, w_55: 11a | w_5: 3 |
  | 56 | w_7: 56a, w_56: 14a | w_8: 3 |
  | 63 | w_63: 21a | w_7: 3, w_9: 3 |
  | 64 | w_64: 32a | – |
  | 72 | none | w_8: 2, w_9: 3, w_72: 2 |
  | 75 | w_75: 15a | w_3: 3, w_25: 3 |
  | 81 | w_81: 27a | – |

  The same script recomputes L(A,1)/Ω_A (`LRatio`) for every simple factor A of J_0(N), and all of them are nonzero,
  which reproduces Lemma 1.1. Whether some X_0(N) also has a degree 2 map to an elliptic curve that does not come from
  an Atkin–Lehner involution (for example for 63 or 72) does not matter here: such a curve is an isogeny factor of
  J_0(N), so it has rank 0 too. The levels.tsv `families` column is therefore "-" for every level.

## How the tables were read

- Each table row "P_i" is one K-point (K = Q(θ), θ² = the printed d, which is squarefree in every row).
  Its closed point is {P_i, P_i^σ}, so each row stands for exactly one closed point (multiplicity 1). Points
  with the same j-invariant get separate rows with their own coordinates, for example the four rows with j = -3375 on X_0(44). The
  AL diagrams show how P_i, P_i^σ and P_j, P_j^σ are permuted by the w_d.
- j = a + b θ with θ = √d, so a and b are read off directly. Non-rational j-invariants occur at
  34 (P_5, P_6), 45 (P_3–P_6), 51 (P_3), 55 (P_4, P_5) and 75 (P_1). For 34 P_5 and P_6 the printed j is the j of P^σ, not of
  the printed P (with θ = Magma's √−15). This is still the j of one of the two conjugate points of the same
  closed point, so it is kept as printed.
- extract.py parses the LaTeX tables into `tables_raw.tsv` (printed strings plus Magma expressions) and
  `os19_data.m`. make_tsv.py builds `points.tsv`, `levels.tsv` and `not_isolated.tsv`. Its only
  correction is the j-invariant of X_0(75) P_2 and P_3 (below). The ref column is "Table 8.k (arXiv v3)".
- Genera: python `genus_X0` agrees with the printed genus for all 15 levels, and so does the genus of the recomputed
  canonical model (checks/logs/check_N.log, line MODEL).

## Magma checks (checks/, Magma V2.30-1, each job < 1 min except as noted)

- `checks/os_modEqns_copy.m`: a verbatim copy of the authors' `modeqns`, which I read before use. It computes
  the canonical model from `CuspForms(N)` and the j-map through X_0(n), n the largest proper divisor of N. It
  proves the j-map by the pole-degree argument and returns the Atkin–Lehner matrices.
- `checks/check_points.m` (logs `checks/logs/check_N.log`): compares the printed model with the recomputed one
  (ideal equality), checks that each printed point lies on the model, evaluates the j-map there, compares the result with
  the printed j, computes the CM discriminant (`HasComplexMultiplication`), checks that the rows are pairwise
  distinct closed points, and computes the AL images of each point. The AL images reproduce every printed diagram,
  apart from the label misprints at 55 P_1 and 38 P_3 noted below (item 7). The `note` column of points.tsv lists the d with
  w_d(P) = P^σ.
- `checks/diag_points.m` (logs `diag_N.log`): for the points that are not on the model, it tries all permutations of the
  coordinates and θ → ±θ, then lists the K-points of the model in the j-fibre over the printed j.
- `checks/check_corr.m` with `checks/os19_corr.m` (logs `checkcorr_N.log`, N = 38, 51, 75, 81): the same as
  check_points.m, with the corrected coordinates of 38 P_1–P_3, 51 P_2, 75 P_1 and 81 P_1. All of them then lie on
  the model and have the printed j and CM.
- `checks/diag_places.m` (log `diagpl_75.log`): finds the degree 2 places over Q with j equal to the printed j of
  X_0(75) P_1, using the zero divisor of j² − Tr(j0) j + Nm(j0).

Results: printed j, field and CM agree with the j-map at the (corrected) coordinates for all 54 rows, except
X_0(75) P_2 and P_3 (printed j is wrong, CM is right). The CM discriminants agree with
HasComplexMultiplication everywhere, including 51 P_3 (−51, over Q(√17)) and 75 P_1 (−75, over Q(√5)).

## Misprints in the source (arXiv v1 = v2 = v3)

1. **X_0(75), P_2 and P_3 (Table 8.14): j printed as −12288000, which is wrong. It should be −32768.** The printed
   coordinates of both points lie on the recomputed model, and the proven j-map gives −32768 at both. The
   printed CM discriminant is −11, and −32768 is the j-invariant of discriminant −11, while −12288000 is that of −27.
   The value −12288000 occurs in the X_0(63) table just before, so it was probably copied from there. Theory agrees: 3 and 5 split in
   Q(√−11), so X_0(75) has 4 Heegner points of discriminant −11 over Q(√−11), which form 2 closed points with
   j = −32768, which fits P_2 and P_3. The main session's fibre count should confirm that there are exactly 2. Corrected in points.tsv (see note).
2. X_0(75), P_1 (Table 8.14): the printed coordinates ((−3θ+1)/2, (θ−3)/2, (−3θ−1)/2, (θ−3)/2, 1), θ² = 5, are
   not on the model. No permutation or sign of θ puts them on it, and they are not on the printed (wrong, see 6) model
   either. `checks/diag_places.m` (log `checks/logs/diagpl_75.log`) finds the degree 2 places with j in {j0, j0^σ}, where j0 is the printed value. There is exactly one,
   with representative ((3θ+1)/2, (−θ−3)/2, (3θ−1)/2, (θ−3)/2, 1). Its conjugate ((−3θ+1)/2, (θ−3)/2, (−3θ−1)/2, (−θ−3)/2, 1)
   differs from the printed tuple only in the 4th coordinate, so the printed (θ−3)/2 should be (−θ−3)/2. At the
   corrected point the j-map gives exactly the printed j = −327201914880 + 146329141248√5, with CM −75
   (`checks/logs/checkcorr_75.log`). The printed j, field and CM are right, and this place is the unique quadratic point
   of X_0(75) with this j. (`diag_points.m` for this point was stopped after about 9 minutes in `Points()`. It printed no permutation match.)
3. X_0(38), P_1, P_2, P_3 (Table 8.2): none of the printed coordinates lies on the printed model, which equals the
   recomputed one. No permutation of the coordinates or sign of θ helps. The j-fibres of the model contain
   exactly one closed point for each printed (K, j):
   j = 0 over Q(√−3) at (0, (−θ−1)/2, −1, 1), a common zero of the numerator and denominator forms of the j-map, where j was computed at the place;
   j = 54000 over Q(√−3) at (0, 0, (−θ−1)/2, 1); and j = 8000 over Q(√−2) at (0, −θ/2, (−θ−2)/2, 1). So the
   printed j, field and CM are right and only the coordinates are wrong (perhaps they were taken from another model).
4. X_0(51), P_2 (Table 8.6): the first coordinate (−θ+1)/9 should be (−θ+5)/9. With this change the point is on the model
   with j = 8000 as printed.
5. X_0(81), P_1 (Table 8.15): the printed tuple (−θ/2, (θ−1)/2, θ/2, , 1) has an empty slot, and (θ−1)/2 should be
   (θ−2)/2. The point is (−θ/2, (θ−2)/2, θ/2, 1), with j = 8000 as printed.
6. Printed models. They do not affect the points.
   - X_0(34): two monomials are misprinted. The model is x³z − x²y² − 3x²z² + 2xy³ + 3xy²z − 3xyz² + 4xz³ − y⁴
     + 4y³z − 6y²z² + 4yz³ − 2z⁴ (the printed version has 2xz³ for 2xy³ and −6x²z² for −6y²z²).
   - X_0(72): the printed model is the model of X_0(75). The recomputed X_0(72) is x₁x₃ − x₂² + x₄², x₁x₄ − x₃²,
     x₁x₅ − x₃x₄ − 2x₅².
   - X_0(75): the printed model is that of X_0(63), printed twice. The X_0(75) model is the one printed under 72:
     x₁x₃ − x₂² − x₄² − 4x₅², x₁x₄ − x₂x₃ + x₂x₅ + x₄x₅ − 3x₅², x₁x₅ − x₂x₄ − x₃x₅.
   All other printed models agree with the recomputed ones (ideal equality).
7. AL diagrams.
   - X_0(55) P_1: the labels "w_5, w_52" and the loop "w_4" should be w_5, w_55 and w_11. Computed:
     w_5(P_1) = w_55(P_1) = P_1^σ and w_11(P_1) = P_1.
   - X_0(38) P_3: the diagram has w_2 and w_19 swapped. Computed with the corrected coordinates: w_2(P_3) = P_3 and
     w_19(P_3) = w_38(P_3) = P_3^σ. Theory agrees: E has CM by Z[√−2], the kernel is E[(√−2)·𝔭_19], w_2 fixes it
     because (√−2) is principal, and w_19 swaps 𝔭_19 with its conjugate.
   - All other diagrams agree with the computation.
8. Cosmetic: X_0(55) P_2 has "T" and X_0(75) P_2 has "t" for θ in the coordinates.

## Per-level summary (number of closed isolated quadratic points = rows)

34: 6, 38: 3, 42: 2, 44: 6, 45: 6, 51: 3, 52: 5, 54: 1, 55: 5, 56: 4, 63: 4, 64: 4, 72: 0, 75: 3, 81: 2.
Total 54.

Left for the main session's recheck: the number of quadratic points above each (K, j). Here I only checked
that each printed row is a point with the printed j, that the rows are pairwise distinct closed points, and, for
38, 51 and 81 the j-fibres over the printed (K, j), and for 75 P_1 the degree 2 places with that j.
