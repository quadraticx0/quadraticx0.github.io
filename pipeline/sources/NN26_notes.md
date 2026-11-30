# Najman–Novak, Quadratic points on modular curves X_0(N) for N ≤ 100

Published: Res. Number Theory 12 (2026), no. 2, Paper No. 23, DOI 10.1007/s40993-026-00713-6.
arXiv: 2508.14480 (v1 of 20 August 2025, before the referee changes; v2 is the corrected version).

`NN26_tables.tsv` is extracted with `pipeline/extract_tex_tables.py` from `main_corrected.tex` of the
authors' Overleaf project (commit 837eb6f, 30 November 2026), the source of arXiv v2. The rows for N = 93 are left out,
because the site takes level 93 from `93.m` of the q100 repository (`NN26-93_tables.tsv`).

Until 30 November 2026 the table was extracted from arXiv v1, and the site corrected four misprints. These
misprints are in arXiv v1 and in the published version, and they are fixed in v2 and in the authors'
correction (`erratum.tex`):

| level | point | printed | correct | evidence |
|---|---|---|---|---|
| 86 | P_2 (j = 54000) | CM −3 | CM −12 | `pipeline/logs/cm.log` |
| 88 | P_2 (j = 16581375) | multiplicity 2 | 4 | `pipeline/logs/88.log`; 88.m asserts 8 points over Q(√−7) |
| 99 | P_2 | j = −32678 | j = −32768 | `pipeline/logs/99.log` (no point above −32678) |
| 99 | P_3 (Q(√33), CM −99) | multiplicity 4 | 1 | `pipeline/logs/99.log`; 99.m asserts 1 |

Also: `99.m` of q100 asserted 4 points over Q(√−11) above j = −32768, whereas `pullback_j` returns 2 (one
quadratic point, as in the table); the fix of that assert is prepared as q100 commit 597a66f (not yet pushed on
30 November 2026).
