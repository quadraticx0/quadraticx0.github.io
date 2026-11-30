#!/usr/bin/env python3
"""Generate alcheck.m: for every point of raw_tables.tsv and every Atkin-Lehner involution w_d of X_0(N)
(d || N, d > 1), test whether w_d(P) = P^sigma, i.e. whether the closed point is a fibre of X_0(N) -> X_0(N)/w_d.
Usage: python3 -I make_alcheck.py   (reads raw_tables.tsv, writes alcheck.m)"""
import csv, os
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
rows = [r for r in csv.DictReader(open(os.path.join(HERE, 'raw_tables.tsv')), delimiter='\t') if r['point'] != '-']
L = ['SetColumns(0);']
for N in sorted({int(r['N']) for r in rows}):
    if N == 48:
        continue  # the two listed points are cusps on Magma's model (see notes.md)
    hall = [d for d in range(2, N + 1) if N % d == 0 and gcd(d, N // d) == 1]
    L.append('C := SmallModularCurve(%d);' % N)
    L.append('W := [* AtkinLehnerInvolution(C, %d, d) : d in %s *];' % (N, hall))
    for r in rows:
        if int(r['N']) != N:
            continue
        L.append('K<w> := QuadraticField(%s); CK := ChangeRing(C, K); s := Automorphisms(K)[2];' % r['d'])
        L.append('P := CK![K!(%s), K!(%s), 1]; Ps := CK![s(P[1]), s(P[2]), s(P[3])];' % (r['x_magma'], r['y_magma']))
        L.append('res := [];')
        L.append('for i in [1..#W] do try Q := CK!Eltseq(ChangeRing(W[i], K)(P)); Append(~res, <%s[i], Q eq Ps>); '
                 'catch e Append(~res, <%s[i], "fail">); end try; end for;' % (hall, hall))
        L.append('printf "AL N=%%o name=%%o fibre_of=%%o all=%%o\\n", %d, "%s", [t[1] : t in res | Type(t[2]) eq BoolElt and t[2]], res;'
                 % (N, r['point']))
L.append('print "SEARCH_DONE";')
L.append('quit;')
open(os.path.join(HERE, 'alcheck.m'), 'w').write('\n'.join(L) + '\n')
