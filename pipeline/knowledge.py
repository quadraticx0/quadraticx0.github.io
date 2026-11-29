"""Curated facts: bibliography and what is known about each level N.

Every level on the site must have an entry in LEVELS saying which source determines its quadratic
points and why every quadratic point on it is isolated.
"""

SOURCES = {
    "AKMNOV24": {
        "short": "Adžaga, Keller, Michaud-Jacobs, Najman, Ozman, Vukorepa (2024)",
        "tag": "Adžaga et al. 2024",
        "cite": "N. Adžaga, T. Keller, P. Michaud-Jacobs, F. Najman, E. Ozman, B. Vukorepa, "
                "Computing quadratic points on modular curves X_0(N), Math. Comp. 93 (2024), 1371-1397.",
        "url": "https://arxiv.org/abs/2303.12566",
        "code": "https://github.com/TimoKellerMath/QuadraticPoints",
        "theorem": "Theorem 1.2 and the tables in Section 4",
        "errata": "https://web.math.pmf.unizg.hr/~fnajman/errata_computing_quadratic_points.txt",
    },
    "NN26": {
        "short": "Najman, Novak (2026)",
        "tag": "Najman–Novak 2026",
        "cite": "F. Najman, I. Novak, Quadratic points on modular curves X_0(N) for N ≤ 100, "
                "Res. Number Theory 12 (2026), 23.",
        "url": "https://arxiv.org/abs/2508.14480",
        "code": "https://github.com/F-Najman/q100",
        "theorem": "Section 4 and the tables in Section 5",
    },
    "NN26-93": {
        "short": "Najman, Novak (2026), level 93",
        "tag": "Najman–Novak 2026, 93.m",
        "cite": "F. Najman, I. Novak, Quadratic points on modular curves X_0(N) for N ≤ 100, "
                "Res. Number Theory 12 (2026), 23; the level N = 93, missing from the paper, is done in "
                "the file 93.m of the paper's repository.",
        "url": "https://github.com/F-Najman/q100/blob/501d421d7ebc26d8129d3fc4e4b1121e67688881/93.m",
        "code": "https://github.com/F-Najman/q100",
        "theorem": "the file 93.m",
    },
    "HS91": {
        "short": "Harris, Silverman (1991)",
        "cite": "J. Harris, J. H. Silverman, Bielliptic curves and symmetric products, "
                "Proc. Amer. Math. Soc. 112 (1991), 347-356.",
        "url": "https://doi.org/10.2307/2048726",
    },
    "BELOV19": {
        "short": "Bourdon, Ejder, Liu, Odumodu, Viray (2019)",
        "cite": "A. Bourdon, Ö. Ejder, Y. Liu, F. Odumodu, B. Viray, On the level of modular curves that "
                "give rise to isolated j-invariants, Adv. Math. 357 (2019), 106824.",
        "url": "https://doi.org/10.1016/j.aim.2019.106824",
    },
}

# Levels whose quadratic points have been determined, with the source and the reason that every
# quadratic point is isolated.  "finite" means: the source proves that X_0(N) has only finitely many
# quadratic points, so every quadratic point is isolated (see about.html).
_AKMNOV = [58, 68, 74, 76, 80, 85, 97, 98, 100, 103, 107, 109, 113, 121, 127]
_NN = [66, 70, 78, 82, 84, 86, 87, 88, 90, 96, 99]

LEVELS = {}
for _N in _AKMNOV:
    LEVELS[_N] = {"source": "AKMNOV24", "isolation": "finite"}
for _N in _NN:
    LEVELS[_N] = {"source": "NN26", "isolation": "finite"}
LEVELS[93] = {"source": "NN26-93", "isolation": "finite"}

# Corrections to the printed source tables.  seed_import.py checks the printed value against the
# extracted table (pipeline/sources/*.tsv), applies the correction, and attaches the note to the points.
CORRECTIONS = [
    {"source": "NN26", "N": 99, "point": "P_2", "column": "j_printed", "printed": "-32678", "corrected": "-32768",
     "note": "The table for X_0(99) in [NN26] prints j = −32678, a misprint: that j-invariant has no CM, while the "
             "CM discriminant −11 printed in the same row belongs to j = −32768. The Magma recheck finds exactly one "
             "point of X_0(99) over Q(√−11) with j = −32768 and none with j = −32678."},
    {"source": "NN26", "N": 99, "point": "P_3", "column": "multiplicity", "printed": "4", "corrected": "1",
     "note": "The table for X_0(99) in [NN26] gives this point multiplicity 4. There is exactly one: the Magma recheck "
             "finds a single point of X_0(99) over Q(√33) above this j-invariant, and so does the file 99.m of the "
             "paper's repository (assert #CMpts eq 1)."},
    {"source": "NN26", "N": 88, "point": "P_2", "column": "multiplicity", "printed": "2", "corrected": "4",
     "note": "The table for X_0(88) in [NN26] gives multiplicity 2 for j = 16581375. There are 4 such points (8 points "
             "over Q(√−7), in conjugate pairs): the Magma recheck finds them, and so does the file 88.m of the paper's "
             "repository (assert #CMpts eq 8). The cyclic subgroups of order 8 rational over Q(√−7) on a curve with "
             "j = 16581375 are the kernels of the 2-power isogenies through the curve with j = −3375 that do not "
             "backtrack (4 of them), and there are 2 choices of the 11-part."},
    {"source": "NN26", "N": 86, "point": "P_2", "column": "cm_printed", "printed": "-3", "corrected": "-12",
     "note": "The table for X_0(86) in [NN26] prints CM discriminant −3; the j-invariant 54000 has CM by the order "
             "of discriminant −12."},
]
