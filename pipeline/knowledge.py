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
                "Res. Number Theory 12 (2026), 23; the level N = 93 and the corrections are in arXiv:2508.14480v2.",
        "url": "https://arxiv.org/abs/2508.14480",
        "code": "https://github.com/F-Najman/q100",
        "theorem": "Section 4 and the tables in Section 5",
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
_NN = [66, 70, 78, 82, 84, 86, 87, 88, 90, 93, 96, 99]

LEVELS = {}
for _N in _AKMNOV:
    LEVELS[_N] = {"source": "AKMNOV24", "isolation": "finite"}
for _N in _NN:
    LEVELS[_N] = {"source": "NN26", "isolation": "finite"}

# Corrections to the printed source tables.  seed_import.py checks the printed value against the
# extracted table (pipeline/sources/*.tsv), applies the correction, and attaches the note to the points.
CORRECTIONS = []
# The Najman-Novak tables (pipeline/sources/NN26_tables.tsv) are extracted from the source of arXiv:2508.14480v2,
# which adds the level 93 (Table 12) and fixes the four misprints of arXiv v1 and of the published version;
# see pipeline/sources/NN26_notes.md.


# ---------------------------------------------------------------------------------------------------
# Sources extracted by staged imports (pipeline/sources/<KEY>/points.tsv, levels.tsv, notes.md).
SOURCES.update({
    "BN15": {
        "short": "Bruin, Najman (2015)",
        "tag": "Bruin–Najman 2015",
        "cite": "P. Bruin, F. Najman, Hyperelliptic modular curves X_0(n) and isogenies of elliptic curves over "
                "quadratic fields, LMS J. Comput. Math. 18 (2015), 578-602.",
        "url": "https://arxiv.org/abs/1406.0655",
        "doi": "https://doi.org/10.1112/S1461157015000157",
        "theorem": "the tables of Section 6 (arXiv v7, which corrects the published tables)",
    },
})

SOURCES.update({
    "NV23": {
        "short": "Najman, Vukorepa (2023)",
        "tag": "Najman–Vukorepa 2023",
        "cite": "F. Najman, B. Vukorepa, Quadratic points on bielliptic modular curves, Math. Comp. 92 (2023), 1791-1816.",
        "url": "https://arxiv.org/abs/2112.03226",
        "doi": "https://doi.org/10.1090/mcom/3805",
        "theorem": "Theorem 3.2 and Section 9",
        "errata": "https://web.math.pmf.unizg.hr/~fnajman/errata_bielliptic.txt",
    },
})

SOURCES.update({
    "OS19": {
        "short": "Ozman, Siksek (2019)",
        "tag": "Ozman–Siksek 2019",
        "cite": "E. Ozman, S. Siksek, Quadratic points on modular curves, Math. Comp. 88 (2019), 2461-2484.",
        "url": "https://arxiv.org/abs/1806.08192",
        "doi": "https://doi.org/10.1090/mcom/3407",
        "theorem": "the Main Theorem and Tables 8.1-8.15 (arXiv v3)",
    },
})

SOURCES.update({
    "Bal21": {
        "short": "Balçık (2021)", "tag": "Balçık 2021",
        "cite": "I. Balçık, Growth of odd torsion over imaginary quadratic fields of class number 1, preprint, arXiv:2111.11399.",
        "url": "https://arxiv.org/abs/2111.11399", "theorem": "Theorem 3.2 and its table (arXiv v2)",
    },
    "Vuk22": {
        "short": "Vukorepa (2022)", "tag": "Vukorepa 2022",
        "cite": "B. Vukorepa, Isogenies over quadratic fields of elliptic curves with rational j-invariant, preprint, arXiv:2203.10672.",
        "url": "https://arxiv.org/abs/2203.10672", "theorem": "Sections 13.4-13.5",
    },
    "BNP24": {
        "short": "Banwait, Najman, Padurariu (2024)", "tag": "Banwait–Najman–Padurariu 2024",
        "cite": "B. S. Banwait, F. Najman, O. Padurariu, Cyclic isogenies of elliptic curves over fixed quadratic fields, "
                "Math. Comp. 93 (2024), 841-862.",
        "url": "https://arxiv.org/abs/2206.08891", "doi": "https://doi.org/10.1090/mcom/3894",
        "theorem": "Theorem 1.5 and Tables 7.1, 7.2 (arXiv v3)",
    },
    "Gal99": {
        "short": "Galbraith (1999)", "tag": "Galbraith 1999",
        "cite": "S. D. Galbraith, Rational points on X_0^+(p), Experiment. Math. 8 (1999), 311-318.",
        "url": "https://doi.org/10.1080/10586458.1999.10504621",
    },
    "Gal02": {
        "short": "Galbraith (2002)", "tag": "Galbraith 2002",
        "cite": "S. D. Galbraith, Rational points on X_0^+(N) and quadratic Q-curves, J. Théor. Nombres Bordeaux 14 (2002), 205-219.",
        "url": "https://doi.org/10.5802/jtnb.354",
    },
})

SOURCES.update({
    "Box21": {
        "short": "Box (2021)", "tag": "Box 2021",
        "cite": "J. Box, Quadratic points on modular curves with infinite Mordell-Weil group, Math. Comp. 90 (2021), 321-343.",
        "url": "https://arxiv.org/abs/1906.05206", "doi": "https://doi.org/10.1090/mcom/3547",
        "code": "https://github.com/joshabox/quadraticpoints",
        "theorem": "Theorem 1.1 and the tables of Section 4 (arXiv v3)",
    },
})

SOURCES.update({
    "N26b": {
        "short": "Najman 2026 (unpublished)",
        "tag": "Najman 2026 (unpublished)",
        "cite": "F. Najman, Quadratic points on X₀(N) for levels 201–300, 2026 (unpublished).",
        "url": "proofs/najman-2026-300.html",
        "code": "proofs/najman-2026-300.zip",
        "theorem": "Classification at the indicated level",
    },
    "N26c": {
        "short": "Najman 2026 (unpublished)",
        "tag": "Najman 2026 (unpublished)",
        "cite": "F. Najman, Quadratic points on X₀(N) for levels 301–400, 2026 (unpublished).",
        "url": "proofs/najman-2026-400.html",
        "code": "proofs/najman-2026-400.zip",
        "theorem": "Classification at the indicated level",
    },
    "N26": {
        "short": "Najman 2026 (unpublished)",
        "tag": "Najman 2026 (unpublished)",
        "cite": "F. Najman, Quadratic points on X₀(N) through level 200, 2026 (unpublished).",
        "url": "proofs/najman-2026.html",
        "code": "proofs/najman-2026.zip",
        "theorem": "Classification through level 200",
    },
    "MJN": {
        "short": "Michaud-Jacobs and Najman",
        "tag": "Michaud-Jacobs–Najman",
        "cite": "P. Michaud-Jacobs and F. Najman, Quadratic points on X₀(163).",
        "url": "https://arxiv.org/abs/2310.10432",
        "theorem": "Theorem 1 and Table 1",
    },
})

_STAGED = ["N26", "N26b", "N26c", "BN15", "NV23", "OS19", "MISC", "Box21"]


def _family_tokens(spec):
    """'hyp:w_11;ell:w_43:43a1:1' -> (['hyp', 'w43'], human readable text)."""
    toks, text = [], []
    for f in [x for x in spec.split(';') if x and x != '-']:
        parts = f.split(':')
        if parts[0] == 'hyp':
            toks.append('hyp')
            if parts[1] == 'nonAL':
                text.append('the fibres of the hyperelliptic map (the hyperelliptic involution is not an Atkin–Lehner involution)')
            else:
                text.append('the fibres of the hyperelliptic map X_0(N) → X_0(N)/%s ≅ ℙ¹' % parts[1])
        elif parts[0] == 'ell':
            d = parts[1].replace('w_', '').replace('w', '')
            toks.append('w' + d)
            text.append('the pullbacks of the rational points of X_0(N)/w_%s, the elliptic curve %s of rank %s' % (d, parts[2], parts[3]))
        else:
            raise ValueError(f)
    return toks, '; '.join(text)


def _load_staged():
    import csv, os
    here = os.path.dirname(os.path.abspath(__file__))
    for key in _STAGED:
        with open(os.path.join(here, 'sources', key, 'levels.tsv'), encoding='utf-8') as f:
            for r in csv.DictReader(f, delimiter='\t'):
                N = int(r['N'])
                toks, text = _family_tokens(r['families'])
                if int(r['genus']) <= 1:
                    iso = 'genus'
                elif int(r['genus']) == 2 and any(t.startswith('w') for t in toks):
                    iso = 'rank'      # genus 2 with a positive rank elliptic quotient: J_0(N)(Q) has positive rank (N = 37)
                elif r['finite'] == 'yes':
                    iso = 'finite'
                elif toks:
                    iso = 'families'
                else:
                    iso = 'rank'      # genus 2 with positive rank (N = 37)
                LEVELS[N] = {"source": r['source'], "isolation": iso, "families": toks,
                             "families_text": text.replace('X_0(N)', 'X_0(%d)' % N), "reason": r['reason'], "ref": r['ref']}


_load_staged()


# Notes shown on level pages: differences between published and arXiv versions, misprints that do not
# change the data, and points that a source lists but that are not isolated quadratic points.
LEVEL_NOTES = {
    22: "The published version of [BN15] misses the points P_13–P_16 over Q(√−2); they were added in arXiv v6. The site follows arXiv v7.",
    23: "The published Table 2 of [BN15] lists three more points (P_5, P_6, P_9 there). They have rational x-coordinate, so they are fibres of the "
        "hyperelliptic map and not isolated; they were removed in arXiv v4. The site follows arXiv v7, whose numbering differs.",
    26: "The published version of [BN15] misses the points P_11 and P_12 over Q(i); they were added in arXiv v6. The site follows arXiv v7.",
    29: "The published Table 5 of [BN15] prints P_2 with y = w − 1, which is not on the curve; arXiv v7 has y = −1.",
    46: "The published Table 13 of [BN15] says that X_0(46) has no exceptional quadratic points; arXiv v6 adds P_1 and P_2 over Q(√−7). "
        "The site follows arXiv v7.",
    48: "Table 15 of [BN15] (every version) lists two points over Q(i) with CM discriminant −16. They are the two cusps of X_0(48) defined over Q(i): "
        "Magma's cusp places of X_0(48) are exactly these points, and the 3-division polynomial of an elliptic curve with j = 287496 is "
        "irreducible over Q(i), so no such curve has a cyclic 48-isogeny over Q(i); the Magma recheck finds no point of X_0(48) over Q(i) with "
        "j = 287496 (pipeline/logs/48_check.log). So X_0(48) has no isolated quadratic points.",
    38: "The coordinates printed for P_1, P_2, P_3 in [OS19] are not on the model; their field, j-invariant and CM discriminant are correct.",
    51: "The first coordinate of P_2 in [OS19] is printed as (1−θ)/9 and should be (5−θ)/9; field, j-invariant and CM are correct.",
    75: "In [OS19], P_1 has a misprinted fourth coordinate and P_2, P_3 a misprinted j-invariant (see the points).",
    37: "[Box21] lists quadratic points on X_0(37) (P_1 over Q(√−3), with j = −12288000, and R over Q(√37)), but none of them is isolated: "
        "X_0(37) has genus 2 and J_0(37)(Q) has rank 1.",
    53: "The model of X_0(53) printed in arXiv v3 of [Box21] has two misprinted coefficients (v1 and v2 have it right). X_0(53) has no isolated quadratic points.",
    57: "In [Box21] the j-invariant of P_2 is misprinted (see the point).",
    67: "The model printed for X_0(67) in [Box21] is a copy of the model of X_0(57); the points are correct.",
    73: "In [Box21] the field of P_10 is misprinted as Q(i) (see the point), and a coordinate of P_8 is misprinted (1/55 for 1/52; the j-invariant is unaffected).",
    91: "[Vuk22] proves that the quadratic points on X_0(91) are the pair fixed by w_91 (the CM point P, which it prints) and the 8 pullbacks of the "
        "rational points of X_0^+(91), determined by Balakrishnan, Besser, Bianchi and Müller (Israel J. Math. 243 (2021), Example 7.1); it prints "
        "only P. The other 8 points are taken from Galbraith's table of the rational points of X_0^+(91) [Gal02, Section 9].",
    125: "arXiv v2 of [BNP24] has the wrong sign in the rational part of the j-invariant of the point over Q(√509); arXiv v3 (the final version) and "
         "[Gal02, Section 10], where the point already appears, have the sign used here.",
    81: "The coordinates of P_1 in [OS19] have an empty slot and (θ−1)/2 where (θ−2)/2 is meant; field, j-invariant and CM are correct.",
}


# Levels of genus 0 and 1: no isolated quadratic points (Riemann-Roch; see about.html#isolated).
SOURCES["genus01"] = {
    "short": "genus ≤ 1",
    "tag": "genus ≤ 1",
    "cite": "No source needed: X_0(N) has genus 0 or 1, so by Riemann–Roch every effective divisor of degree 2 moves in a pencil, "
            "and no quadratic point is isolated.",
    "url": "about.html#isolated",
}
GENUS01 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25, 11, 14, 15, 17, 19, 20, 21, 24, 27, 32, 36, 49]
for _N in GENUS01:
    LEVELS[_N] = {"source": "genus01", "isolation": "genus", "families": [], "families_text": ""}

LEVEL_NOTES.update({n: r["reason"] for n, r in LEVELS.items() if r["source"] in ("N26", "N26b", "N26c")})
LEVEL_NOTES[311] += (" The j-invariant of the non-CM point is the one printed by Galbraith [Gal99, Table 1]; "
                     "§5.1 of arXiv:2105.04811, which quotes it, prints the coefficient of √39816211853 ten times too large.")
