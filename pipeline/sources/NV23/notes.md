# NV23: Najman–Vukorepa, quadratic points on bielliptic X_0(N)

Staging extraction, 2026-11-29. Levels: 60, 62, 69, 79, 83, 89, 92, 94, 95, 101, 119, 131.

## Source

F. Najman and B. Vukorepa, *Quadratic points on bielliptic modular curves*,
Math. Comp. **92** (2023), no. 342, 1791–1816. DOI 10.1090/mcom/3805 (published online 9 Feb 2023).
arXiv:2112.03226 (v1 6 Dec 2021; v2 30 Oct 2022, with the comment "25 pages, accepted version").

How each item was verified:
- Title, authors, arXiv id, versions and dates: the arXiv abstract page (`abs.html`, saved here).
- Journal, volume, issue, pages, DOI and online date: the Crossref API.
- The journal page (doi.org → ams.org) returned HTTP 403, so I could not compare against the
  published text. All theorem, section and proposition numbers below are from **arXiv v2**. The errata
  file cites "Proposition 2.3", "Theorem 3.2", "Proposition 5.5" and "Section 9.1", and each of these
  is the matching item in v2. So the published numbering very probably equals v2's (UNVERIFIED directly).
- `~/homepage/public_html/bielliptic.pdf` (built 4 Dec 2021, i.e. about v1) has the same results:
  the same Theorem 3.2, the same tables for 95 and 119, and the same "no exceptional points" statements.
  Its final section is numbered 8 instead of 9.

## Version used, and how it was extracted

- arXiv e-print of v2: `arxiv_src/eprint.bin` (sha256 cee9f6f6…), unpacked to
  `arxiv_src/x/biellipticv4.tex` (sha256 018d49c5…, dated 30 Oct 2022).
- The data are small: two tables (X_0(95): one row; X_0(119): two rows), Theorem 3.2 with its proof, and
  one sentence each for 60, 79, 83, 89, 101 and 131. I read them by hand from the TeX. No table-extraction
  script was needed.
- Checks: everything is in `checks/` (scripts and logs). Each Magma job was run on its own with
  `nice -n 10 magma -b`, on Magma V2.30-1.
  - `curves_cm.m` checks the printed quotient curves: conductor, Cremona label, minimal model, rank and
    generator. It also checks the CM discriminants, and the order of the point in errata item 3.
  - `lmfdb_labels.py` maps Cremona labels to LMFDB labels and gives ranks and torsion, from the public
    LMFDB mirror.
  - `cm_subgroups.m` counts the K-rational cyclic subgroups for the CM points (gives the multiplicities).
  - `tex_models_to_magma.py` turns the printed models of X_0(95) and X_0(119) into `models_95_119.m`.
    `al_95_119.m` then checks that the printed points lie on those models, and which Atkin–Lehner
    involution the diagonal sign change is.
  - `al_quotient_genera.m` gives the genus of every X_0(N)/w_d. Where that genus is 1, it also gives the
    curve and its analytic rank.
- The errata file `errata_web.txt` was downloaded from the homepage URL. It is byte-identical to
  `~/homepage/public_html/errata_bielliptic.txt` (commit 1feca82, 10 Nov 2026).

## Errata (4 items; "the quadratic-point classifications are unchanged")

1. Prop. 2.3: X_0^+(2d) should be X_0^+(4d). The proof and its use (n = 92 in Thm 3.2) already use
   X_0^+(4d) = X_0^+(92). This does not affect any point.
2. Prop. 5.5: the printed group "J_0(92)(Q) ≃ Z/11 × Z/22 × Z/66" is the torsion subgroup. J_0(92) has rank 1
   (Table 1), and its rank-1 factor is 92.a1 = Cremona 92b1. This does not affect any point.
3. Section 9.1 (X_0(60)): on C = X_0(60)/w_15 : y^2 = x^3 + x^2 − x (= 20.a3, Cremona 20a2, C(Q) ≅ Z/6),
   the point printed as the generator, Q_C = (1, −1), has order 3. The point (−1, 1) has order 6.
   **Confirmed with Magma** (`curves_cm.log`). This does not affect any point.
4. Proof of Thm 3.2, level 69: the j = −2^15 points over Q(√−11) must be obtained from the CM argument,
   not from the exceptional points of X_0(23). This fits the CM computation below: these points map to
   points P of X_0(23) with w_23(P) = P^σ, i.e. non-exceptional points. The statement of Thm 3.2(b) is
   unchanged, and I use it as printed.

Other misprints, all harmless:
- Section 9 says "points on X_0(n) which **no** not lie in b^{-1}(C(Q))". It should be "do not".
- The model of X_0^+(89) in Section 9.4, y^2 − 19xy − y = x^3 − 89x^2 − 10x, is not minimal. It is 89a1 = 89.a1.
- v1 says "quadratic points on quadratic points on X_0(89)". This is fixed in v2.

## Genera

All 12 agree with the paper's Table 1 and with `common.genus_X0`:
60:7, 62:7, 69:7, 79:6, 83:7, 89:7, 92:10, 94:11, 95:9, 101:8, 119:11, 131:11.
The cuspidal modular-symbol spaces in `al_quotient_genera.log` have the same dimensions.

## Per-level conclusions

| N | finite? | families | isolated quadratic points |
|---|---|---|---|
| 60 | yes | – | none (no non-cuspidal quadratic points, §9.1) |
| 62 | yes | – | j=0 and j=54000 over Q(√−3), 1 closed point each (Thm 3.2(a)) |
| 69 | yes | – | j=−32768 over Q(√−11), 2 closed points (Thm 3.2(b)) |
| 79 | no | ell:w_79:79.a1:1 | none (§9.2: no exceptional points) |
| 83 | no | ell:w_83:83.a1:1 | none (§9.3) |
| 89 | no | ell:w_89:89.a1:1 | none (§9.4) |
| 92 | yes | – | j=−3375 (4 closed points) and j=16581375 (2) over Q(√−7) (Thm 3.2(c)) |
| 94 | yes | – | none (Thm 3.2(d)) |
| 95 | yes | – | P_1: j=−884736 over Q(√−19) (§9.5 table of all quadratic points) |
| 101 | no | ell:w_101:101.a1:1 | none (§9.6) |
| 119 | yes | – | P_1, P_2: j=−884736 over Q(√−19) (§9.7 table of all quadratic points) |
| 131 | no | ell:w_131:131.a1:1 | none (§9.8) |

That is 13 isolated quadratic points in all: 62: 2, 69: 2, 92: 6, 95: 1, 119: 2.

### Infinite levels (79, 83, 89, 101, 131)

- These are primes, so Aut(X_0(p)) = {1, w_p} (Ogg). None of them is hyperelliptic (Ogg's list).
- X_0^+(p) is the elliptic curve printed in §9. Magma identifies them (`curves_cm.log`) as 79a1, 83a1,
  89a1, 101a1 and 131a1. Their LMFDB labels are 79.a1, 83.a1, 89.a1, 101.a1 and 131.a1, each of rank 1.
  For 89 the label matters: 89.a1 = 89a1 has rank 1, while 89.b2 = 89b1 has rank 0.
  The printed generators Q_C generate the Mordell–Weil groups.
- The paper's argument (§7.3–7.5, §8) shows that an unknown quadratic point Q satisfies w_p(Q) = Q.
  Either w_p swaps the two conjugates, and then Q is a pullback of a point of X_0^+(p)(Q), or w_p fixes
  both. In the second case the conjugates are CM fixed points of w_p, and none of these is quadratic.
- The paper then states "There are no exceptional non-cuspidal quadratic points". So every non-cuspidal
  quadratic point is a fibre of the bielliptic map to a rank-1 curve, which makes it AV-parametrized.
  There are 0 isolated points. The source lists no individual points for these levels, so
  `not_isolated.tsv` has only its header.

### Finite levels: interpretation and conversions

- **Multiplicities for 62, 69 and 92.** The paper gives only the field and the j-invariants (Thm 3.2).
  For 62 the proof also says "one point each". I computed the number of closed points as
  #(K-points above j)/2. Galois acts freely because X_0(N)(Q) has only cusps for these N (Mazur–Kenku).
  - For j ≠ 0, 1728, the K-points above j are the K-rational cyclic subgroups of order N. Their number is
    the product over the prime powers ℓ^k exactly dividing N:
    - odd ℓ: the number of kernel polynomials of degree (ℓ−1)/2 over K;
    - ℓ^k = 4: the number of K-roots of the 4-division polynomial that are not 2-torsion. A cyclic ⟨P⟩
      of order 4 is K-rational exactly when x(P) ∈ K.
  - Magma results (`cm_subgroups_*.log`). In every case the other factors have degree larger than (ℓ−1)/2.
    - 69, Q(√−11), j=−32768: ψ_3 factor degrees [1,1,2] and ψ_23 [11,11,242]. That is 2·2 = 4 K-points,
      so **2 closed points**.
    - 92, Q(√−7), j=−3375: 4 cyclic 4-subgroups and ψ_23 [11,11,242]. That is 8 K-points, so **4 closed points**.
    - 92, Q(√−7), j=16581375: 2 cyclic 4-subgroups and ψ_23 [11,11,242]. That is 4 K-points, so **2 closed points**.
    - 62, Q(√−3), j=54000: one K-rational 2-subgroup and ψ_31 [15,15,450]. That is 2 K-points, so **1 closed point**.
    - 62, j=0: Aut(E) = μ_6, so I counted by hand. Above j=0 there is exactly one point of X_0(2), and μ_3
      permutes the three 2-subgroups transitively. The 31-part has 2 K-rational subgroups, E[𝔮] and E[𝔮'];
      Magma also gives ψ_31 [15,15,450] over K. That is 2 K-points, so **1 closed point**, as in the proof
      ("one point each").
    - 95 and 119: this reproduces the tables. For 95, ψ_5 [2,2,8] and ψ_19 [9,171] give 2 K-points, so 1 closed point.
      For 119, ψ_7 [3,3,18] and ψ_17 [8,8,128] give 4 K-points, so 2 closed points.
  - The same method gives 2 for N = 93, j = −32768 over Q(√−11). The site already has 2 there (NN26-93).
  - All of this should be confirmed by the planned fibre-count recheck. The expected counts per (N, K, j) are:
    62/−3/0: 1, 62/−3/54000: 1, 69/−11/−32768: 2, 92/−7/−3375: 4, 92/−7/16581375: 2,
    95/−19/−884736: 1, 119/−19/−884736: 2.
- **Point names.** The paper gives no names for 62, 69 and 92. I used "Thm 3.2(x), j=…". For 95 and
  119 I used the paper's names P_1 and P_2.
- **CM discriminants.** HasComplexMultiplication gives: 0 → −3, 54000 → −12, −32768 → −11,
  −3375 → −7, 16581375 → −28, −884736 → −19. The paper's 95 and 119 tables say −19, which agrees.
- **j-invariants.** All are rational, so b = 0 in every row. "−2^15" was converted to −32768.
- **Finiteness, and why all points are isolated.**
  - J_0(N) has rank 0 for 60, 62, 69, 94, 95 and 119.
  - For 92 the rank is 1, but Thm 3.2(c) proves finiteness directly. Its rank-1 factor 92.a1 (Cremona 92b1)
    is not an Atkin–Lehner quotient: X_0(92)/w_23 = 92.b2 has rank 0, and /w_4, /w_92 have genus 5 and 4.
  - On each finite level every quadratic point is isolated, by the finiteness lemma; there are rational cusps.

### Atkin–Lehner data in the note column

The **paper** states the following:
- 62: the two points are the pullbacks of the two non-cuspidal rational points of X_0(62)/w_31 = 62.a4
  (Cremona 62a1, rank 0, #C(Q) = 4).
- 69, 92, 94: X_0(N)/w_p for p = 23, 23, 47 is 69.a2, 92.b2 and 94.a2 respectively. Each has only
  cuspidal rational points, with 2, 3 and 2 points. So no quadratic point on these levels is a w_p-pullback.
  The LMFDB mirror confirms the ranks (0) and the torsion orders.
- 95, 119: the quotient used for the computation is C = X_0(95)/w_19 (genus 3) and X_0(119)/w_17
  (genus 4) respectively. The tables list all quadratic points, not only the exceptional ones.

I **checked** the following on the printed models (`al_95_119.log`):
- The points lie on the models.
- The diagonal sign change, x0..x5 ↦ −x0..−x5 for 95 and x0..x6 ↦ −x0..−x6 for 119, preserves the
  printed equations. Its +1 eigenspace has dimension 3 for 95 and 4 for 119.
- Among the Atkin–Lehner involutions, only w_19 on X_0(95) has a genus-3 quotient, and only w_17 on
  X_0(119) a genus-4 one. Since Aut = B(N) for squarefree N ≠ 37, the sign change is w_19 and w_17 respectively.
- Hence w_19(P_1) = P_1 on X_0(95), i.e. a ramification point of the map to C. On X_0(119),
  w_17(P_1) = P_2 and P_1^σ ≠ P_2.

I **derived** the following from CM theory; it is not stated in the paper and is marked "derived" in the notes:
- 69: w_69(P) = P^σ.
- 92: w_92(P) = P^σ for the 2 closed points with C_4 = E[𝔭^2] or E[𝔭'^2]. The other 2 points with
  j = −3375, and both points with j = 16581375, are fibres of no Atkin–Lehner quotient; w_4 swaps these two sets.
- 95: w_5(P_1) = w_95(P_1) = P_1^σ.
- 119: w_119(P_i) = P_i^σ.

All these quotients have only finitely many rational points: X_0^+(69) has genus 2, X_0^+(92) genus 4,
X_0^+(95) and X_0^+(119) genus 1 with rank 0, and X_0(95)/w_5 genus 5. So none of these points lies in
an infinite family.

## Remark for the main session (does not affect this source)

The brief says that every automorphism of X_0(N) is Atkin–Lehner except for N = 37, 63, 108. That holds
only when 4 ∤ N and 9 ∤ N. If 4 | N, the normalizer of Γ_0(N) contains z ↦ z + 1/2, i.e. q ↦ −q.
This is a non-Atkin–Lehner involution defined over Q, because it preserves rational q-expansions.
Kenku–Momose show Aut(X_0(N)) is the image of the normalizer, apart from 37, 63 and 108; this is how
Ogg's non-Atkin–Lehner hyperelliptic involutions on 40 and 48 arise. Here the only levels with 4 | N
are 60 and 92, and both have finitely many quadratic points, so nothing changes. It could matter for
other sources' levels with 4 | N or 9 | N that have infinitely many quadratic points.
