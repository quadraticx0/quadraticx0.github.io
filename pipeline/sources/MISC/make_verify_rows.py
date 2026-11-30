"""Generate verify_rows.m from points.tsv: for every row, check the CM discriminant of j = a + b*sqrt(d)
(rational j: HasComplexMultiplication; j in Q(sqrt 13): root of H_{-91}), and for non-CM rows that
j is not integral and that E -> E^sigma has a K-rational cyclic N-isogeny (chain of prime-degree steps)."""
import csv
rows = list(csv.DictReader(open('points.tsv'), delimiter='\t'))
out = ['SetColumns(0);', 'SetMemoryLimit(4*10^9);', '''
chain := function(K, j, ps)
    R<X> := PolynomialRing(K);
    cur := [<j, K!0, false>];
    for i in [1..#ps] do
        F := ClassicalModularPolynomial(ps[i]);
        new := [];
        for c in cur do
            for r in Roots(Evaluate(F, [R!c[1], X])) do
                if c[3] and i gt 1 and ps[i] eq ps[i-1] and r[1] eq c[2] then continue; end if;
                Append(~new, <r[1], c[1], true>);
            end for;
        end for;
        cur := new;
    end for;
    return [c[1] : c in cur];
end function;''']
primes = {91: [7, 13], 125: [5, 5, 5], 77: [7, 11], 169: [13, 13]}
for r in rows:
    N, d, a, b, cm = int(r['N']), int(r['d']), r['a'], r['b'], r['cm']
    tag = '%s N=%d %s' % (r['source'], N, r['point'])
    out.append('K<s> := QuadraticField(%d); j := K!(%s) + (%s)*s;' % (d, a, b))
    if cm != 'no':
        if b == '0':
            out.append('ok, D := HasComplexMultiplication(EllipticCurveWithjInvariant(Rationals()!j)); printf "ROW %s cm_tsv=%s magma=%%o %%o OK=%%o\\n", ok, D, ok and D eq %s;' % (tag, cm, cm))
        else:
            out.append('printf "ROW %s cm_tsv=%s root_of_H=%%o OK=%%o\\n", Evaluate(HilbertClassPolynomial(%s), j) eq 0, Evaluate(HilbertClassPolynomial(%s), j) eq 0 and not j in Rationals();' % (tag, cm, cm, cm))
    else:
        out.append('e := chain(K, j, %s); printf "ROW %s non-CM integral=%%o reaches_conjugate=%%o OK=%%o\\n", IsIntegral(j), Conjugate(j) in e, (not IsIntegral(j)) and Conjugate(j) in e;' % (primes[N], tag))
out.append('quit;')
open('verify_rows.m', 'w').write('\n'.join(out) + '\n')
