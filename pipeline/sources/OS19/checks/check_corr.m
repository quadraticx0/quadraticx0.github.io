// Same as check_points.m, but with the corrected coordinates of os19_corr.m. Run: nice -n 10 magma -b N:=38 check_corr.m
// Consistency check of the tables of Ozman-Siksek (arXiv:1806.08192v3) for one level N:
//  - recompute the canonical model and j-map with the authors' own function modeqns (verbatim copy),
//  - compare with the printed model,
//  - check that each printed point lies on the model, evaluate the j-map there and compare with the printed j,
//  - CM discriminant of j, Atkin-Lehner images of each point (which w_m send P to P^sigma).
// Run from this directory:  nice -n 10 magma -b N:=34 check_points.m > logs/check_34.log 2>&1
// Output markers: MODEL, PRINTED_MODEL_IN_IDEAL, MODEL_IDEALS_EQUAL, PT, AL, DISTINCT, CHECK_DONE.
SetColumns(0);
if not assigned N then N := 34; elif Type(N) eq MonStgElt then N := StringToInteger(N); end if;
SetMemoryLimit(20*10^9);
load "os_modEqns_copy.m";
load "os19_data.m";
load "os19_corr.m";

g := OSGenus[N];
n := Max([m : m in Divisors(N) | m lt N]);
t0 := Cputime();
X, Z, phi, jd, al, nd := modeqns(N, n);
printf "MODEL N=%o genus=%o n=%o cpu=%o\n", N, Genus(X), n, Cputime(t0);
A := AmbientSpace(X); R := CoordinateRing(A);
eqs := DefiningEquations(X);
printf "COMPUTED_EQNS N=%o %o\n", N, eqs;
pm := OSModel[N](R);
I1 := ideal<R | eqs>; I2 := ideal<R | pm>;
printf "PRINTED_MODEL_IN_IDEAL N=%o %o\n", N, [f in I1 : f in pm];
printf "MODEL_IDEALS_EQUAL N=%o %o\n", N, I1 eq I2;

num := nd[1]; den := nd[2];
alind := [ m : m in Divisors(N) | GCD(m, N div m) eq 1 and m gt 1];
assert #alind eq #al;

normalize := function(c)
    i := Max([k : k in [1..#c] | c[k] ne 0]);
    return [a/c[i] : a in c];
end function;

jAt := function(K, c)
    if Evaluate(den, c) ne 0 then
        return Evaluate(num, c)/Evaluate(den, c), "direct";
    end if;
    XK := ChangeRing(X, K);
    RK := CoordinateRing(AmbientSpace(XK));
    KXK := FunctionField(XK);
    gens := [KXK!(RK.i/RK.g) : i in [1..g-1]] cat [KXK!1];
    jK := Evaluate(ChangeRing(num, K), gens)/Evaluate(ChangeRing(den, K), gens);
    return Evaluate(jK, Place(XK!c)), "place";
end function;

fields := AssociativeArray();
pts := OSPoints[N];
data := [* *];
for p in pts do
    name, d, cf, jf, cmp, dropped := Explode(p);
    if not IsDefined(fields, d) then fields[d] := QuadraticField(d); end if;
    K := fields[d]; t := K.1;
    assert t^2 eq d;
    c := [K!a : a in cf(t)];
    if #c ne g then
        printf "PT N=%o %o d=%o WRONG_NUMBER_OF_COORDS %o (dropped empty slots: %o)\n", N, name, d, #c, dropped;
        continue;
    end if;
    vals := [Evaluate(f, c) : f in eqs];
    onX := &and[v eq 0 : v in vals];
    if not onX then
        printf "PT N=%o %o d=%o NOT_ON_MODEL values=%o\n", N, name, d, vals;
        continue;
    end if;
    jc, how := jAt(K, c);
    jp := K!jf(t);
    tf, D := HasComplexMultiplication(EllipticCurveWithjInvariant(jc));
    printf "PT N=%o %o d=%o on_model=true dropped=%o j_computed=[%o,%o] (a,b in a+b*sqrt(d), via %o) j_printed=[%o,%o] match=%o match_conj=%o CM=%o printedCM=%o\n",
        N, name, d, dropped, Eltseq(jc)[1], Eltseq(jc)[2], how, Eltseq(jp)[1], Eltseq(jp)[2],
        jc eq jp, Conjugate(jc) eq jp, tf select D else 0, cmp;
    Append(~data, <name, d, c>);
end for;

// distinctness of closed points
for i in [1..#data], k in [1..#data] do
    if i lt k and data[i][2] eq data[k][2] then
        ci := normalize(data[i][3]); ck := normalize(data[k][3]);
        ckc := normalize([Conjugate(a) : a in data[k][3]]);
        if ci eq ck or ci eq ckc then
            printf "DISTINCT N=%o %o %o SAME_CLOSED_POINT\n", N, data[i][1], data[k][1];
        end if;
    end if;
end for;
printf "DISTINCT N=%o checked %o points\n", N, #data;

// Atkin-Lehner images
for P in data do
    name, d, c := Explode(P);
    K := fields[d];
    for k in [1..#al] do
        M := ChangeRing(al[k], K);
        img := normalize(Eltseq(Vector(K, c)*Transpose(M)));
        targets := [];
        for Q in data do
            if Q[2] ne d then continue; end if;
            if img eq normalize(Q[3]) then Append(~targets, Q[1]); end if;
            if img eq normalize([Conjugate(a) : a in Q[3]]) then Append(~targets, Q[1] cat "^sigma"); end if;
        end for;
        printf "AL N=%o %o w_%o -> %o\n", N, name, alind[k], #targets gt 0 select targets else ["UNLISTED"];
    end for;
end for;
printf "CHECK_DONE N=%o cpu=%o\n", N, Cputime(t0);
quit;
