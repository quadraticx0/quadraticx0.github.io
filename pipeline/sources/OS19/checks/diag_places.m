// For one printed point of Ozman-Siksek (arXiv:1806.08192v3) with j not in Q: find the degree 2 places of
// X_0(N) (model recomputed with the authors' modeqns) at which j has the printed value (or its conjugate),
// via the zero divisor over Q of j^2 - Tr(j0)*j + Nm(j0). Prints a representative point of each such place.
// Run from this directory:  nice -n 10 magma -b N:=75 PtName:=P_1 diag_places.m > logs/diagpl_75.log 2>&1
SetColumns(0);
if not assigned N then N := 75; elif Type(N) eq MonStgElt then N := StringToInteger(N); end if;
if not assigned PtName then PtName := "P_1"; end if;
SetMemoryLimit(20*10^9);
load "os_modEqns_copy.m";
load "os19_data.m";
g := OSGenus[N];
n := Max([m : m in Divisors(N) | m lt N]);
X, Z, phi, jd, al, nd := modeqns(N, n);
p := [p : p in OSPoints[N] | p[1] eq PtName][1];
name, d, cf, jf, cmp, dropped := Explode(p);
K := QuadraticField(d); t := K.1;
j0 := K!jf(t);
tr := Trace(j0); nm := Norm(j0);
printf "PLACES N=%o %o d=%o j0=%o trace=%o norm=%o\n", N, name, d, j0, tr, nm;
F := jd^2 - tr*jd + nm;
t0 := Cputime();
for pr in Decomposition(Divisor(F)) do
    P := pr[1];
    if pr[2] gt 0 then
        printf "ZERO_PLACE degree=%o mult=%o\n", Degree(P), pr[2];
        if Degree(P) eq 2 then
            R := RepresentativePoint(P);
            L := Ring(Parent(R));
            tf, iso := IsIsomorphic(L, K);
            c := [iso(a) : a in Eltseq(R)];
            i := Max([k : k in [1..#c] | c[k] ne 0]);
            c := [a/c[i] : a in c];
            jv := Evaluate(jd, P);
            printf "PLACE2 N=%o point=%o j(min poly)=%o\n", N, c, MinimalPolynomial(jv);
        end if;
    end if;
end for;
printf "PLACES_DONE N=%o cpu=%o\n", N, Cputime(t0);
quit;
