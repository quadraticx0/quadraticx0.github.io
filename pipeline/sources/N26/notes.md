# Quadratic points through level 200

This import adds the 89 levels missing from
[the previous database](https://github.com/quadraticx0/quadraticx0.github.io/tree/bf767ab36477752a8e219547d833c2dc03bdaf32).
It preserves every earlier label. There are two sources in the import.

* Najman 2026 (unpublished), key N26, accounts for 88 levels including
  19 empty lists, with 320 noncuspidal quadratic points up to conjugation.
  The [proof and level index](../../../proofs/najman-2026.html) give the
  argument for each level. The public page links each source and empty
  count to the corresponding heading.
* For level 163 the source is [Michaud-Jacobs and Najman](https://arxiv.org/abs/2310.10432),
  Theorem 1 and Table 1, key MJN. The nine points use the numbering of
  that table. They match the CM calculation by discriminant.

The inputs to import_source.py are levels.tsv and points.tsv. The rows for
N26 come from the point and level tables in the
[computation archive](../../../proofs/najman-2026.zip). Its labels.tsv
matches computation identifiers to site labels. The field and both rational
coefficients of the invariant agree exactly up to conjugation. Distinct
subgroups can give the same invariant. Keep the CM indices in their original
order. The archive treats cusps separately from the point list.

## Verification

Run the following from the repository root with Magma available. The first
two commands illustrate the process at a single level. The record commands
update the verification data.

    python3 -I pipeline/verify.py --run 193
    python3 -I pipeline/verify.py --record 193
    python3 -I pipeline/verify.py --cm
    python3 -I pipeline/verify.py --record-cm
    python3 pipeline/build.py
    python3 pipeline/build.py --check
    python3 -m unittest discover -s pipeline/tests -p 'test_*.py'

For the 70 new levels with points the driver uses fibres.m in 18 cases
and cm_orbits.m for the other 52. The six old points at level 169 were
checked with both methods, and the canonical pencil log is recorded here.
The checks count the points above the specified field and invariant.
Completeness is proved separately in the cited sources. The archive
includes instructions for reproducing the sieve, rank and Chabauty
calculations. Only the data and reference tests run in GitHub Actions.
