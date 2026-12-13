# Quadratic points at levels 201–300

The source [Najman 2026 (unpublished)](../../../proofs/najman-2026-300.html)
has key N26b. This import adds 100 levels, including 26 empty lists, with
372 noncuspidal quadratic points up to conjugation. All have CM.
All labels [through level 200](https://github.com/quadraticx0/quadraticx0.github.io/tree/3cd5a4c2262e6557b3d6bc696e14f7e700c0b4c7)
are unchanged.

The coordinates in [the CM table](../../../proofs/cm-201-300.tsv)
distinguish subgroups above a common source. The entry P_i at level N
corresponds to row (N,i) and the label in that row. A zero is linked to
its proof in the same way as the source for a nonempty level.
[Quadratic cusp orbits](../../../proofs/cusps-201-300.tsv) are counted separately.

For the proof inputs, independent group calculations and quadratic Chabauty
checks, see the [archive](../../../proofs/najman-2026-300.zip).
For a further check on each group of points with fixed field and j, the
pipeline uses [cm_orbits.m](../../magma/cm_orbits.m). The raw outputs for
nonempty levels are in pipeline/logs/N.log. The all-level CM discriminant
check uses cm_check.m. These checks on the entries are independent of
the argument excluding additional points.
