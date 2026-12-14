# Quadratic points at levels 301–400

The source [Najman 2026 (unpublished)](../../../proofs/najman-2026-400.html)
has key N26c. This import adds 100 levels, including 25 empty lists, with
373 noncuspidal quadratic points up to conjugation. Only the point at level 311 with real quadratic field is non-CM.
All labels [through level 300](https://github.com/quadraticx0/quadraticx0.github.io/tree/77af9394f89753ac3b499558ba59a0216f043c22)
are unchanged.

The coordinates in [the CM table](../../../proofs/cm-301-400.tsv)
distinguish subgroups above a common source. The CM entry P_i at level N
corresponds to row (N,i) and the label in that row. A zero is linked to
its proof in the same way as the source for a nonempty level.
[Quadratic cusp orbits](../../../proofs/cusps-301-400.tsv) are counted separately.

For the proof inputs, independent group calculations and quadratic Chabauty
checks, see the [archive](../../../proofs/najman-2026-400.zip).
For a further check on each group of points with fixed field and j, the
pipeline uses [cm_orbits.m](../../magma/cm_orbits.m) except at level 311.
There [fibres.m](../../magma/fibres.m) checks all four entries using the canonical
pencil. The non-CM entry P_4 has the [corrected coefficient](../../../proofs/najman-2026-400.html#galbraith)
in the exceptional invariant. The raw outputs for
nonempty levels are in pipeline/logs/N.log. The all-level CM discriminant
check uses cm_check.m. These checks on the entries are independent of
the argument excluding additional points.
