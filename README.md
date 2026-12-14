# Isolated quadratic points on X_0(N)

Source of <https://quadraticx0.github.io/>: a list of the isolated quadratic points on the modular curves X_0(N),
for the levels N on which all quadratic points are known. Each point is given with its j-invariant, its field of
definition, the level N, the genus of X_0(N), its source and the result of a recheck in Magma.

For the results through level 200, see the [proof by level](https://quadraticx0.github.io/proofs/najman-2026.html#levels)
and the [import and recheck notes](pipeline/sources/N26/notes.md).

For levels 201–300, see the [proof by level](https://quadraticx0.github.io/proofs/najman-2026-300.html#levels)
and the [import and recheck notes](pipeline/sources/N26b/notes.md).

For levels 301–400, see the [proof by level](https://quadraticx0.github.io/proofs/najman-2026-400.html#levels)
and the [import and recheck notes](pipeline/sources/N26c/notes.md).

## Layout

| path | contents |
|---|---|
| `index.html` (front page: the levels), `points.html`, `level.html`, `point.html`, `about.html`, `submit.html`, `assets/` | the static site (no build step on GitHub); `levels.html` only redirects to `index.html` |
| `data/points/<label>.json` | one file per point (label `N.d.x`: level N, field Q(sqrt(d)), letter x) |
| `data/levels/<N>.json` | one file per level |
| `data/verification/<N>.json` | result of the Magma recheck of a level |
| `data/points.json`, `data/levels.json`, `data/sources.json` | built by `pipeline/build.py`; read by the site |
| `pipeline/knowledge.py` | bibliography, and for each level its source and why its quadratic points are isolated |
| `pipeline/sources/*.tsv` | the tables of the sources, extracted from their arXiv LaTeX by `pipeline/extract_tex_tables.py` |
| `pipeline/seed_import.py` | the initial import of the TSV tables into `data/` (refuses to run again over existing data) |
| `pipeline/sources/<KEY>/` | later sources (Bruin-Najman, Ozman-Siksek, Box, Najman-Vukorepa, and others): `points.tsv`, `levels.tsv`, `notes.md`, the extraction scripts and their Magma checks |
| `pipeline/import_source.py` | adds the levels of one `pipeline/sources/<KEY>/` to `data/` (only levels not yet on the site) |
| `pipeline/verify.py`, `pipeline/magma/` | the Magma rechecks (`fibre_counts.m`, `fibre_counts_v2.m` with the infinite families, `cm_check.m`) |
| `pipeline/logs/` | the logs of the rechecks |
| `pipeline/external/q100` | git submodule: <https://github.com/F-Najman/q100> at a fixed revision (models and j-maps of X_0(N), code of Adžaga et al.) |

## Checks

```sh
python3 pipeline/build.py --check                                  # data consistent, built files up to date (CI)
python3 -m unittest discover -s pipeline/tests -p 'test_*.py'      # CI
git submodule update --init
python3 pipeline/verify.py --run 103 && python3 pipeline/verify.py --record 103   # Magma recheck of one level
python3 pipeline/verify.py --cm && python3 pipeline/verify.py --record-cm         # CM discriminants
python3 pipeline/build.py
```

For the N26 and MJN import and for level 169 the recheck uses a canonical pencil or CM orbits.
For the earlier tables the recheck computes, for every field K and j-invariant occurring among its points, the number of
quadratic points of X_0(N) above that j-invariant (all K-points of the fibre of the j-map on the canonical model,
including those in the base locus of the j-map's defining equations), and compares it with the number of points
listed. Completeness of the list of a level is the theorem of its source and is not rechecked.

## Adding points

Submissions come in as GitHub issues (see `submit.html`). A new level needs an entry in `pipeline/knowledge.py`
(source, and why its quadratic points are isolated), a file in `data/levels/`, one file per point in
`data/points/` with a new label (labels are never reused or renumbered), a recheck, and `pipeline/build.py`.
