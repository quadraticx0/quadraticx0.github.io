// Diagnose printed points of Ozman-Siksek (arXiv:1806.08192v3) that do not lie on the model of X_0(N):
//  (a) try all permutations of the printed coordinates, with theta -> +-theta;
//  (b) list the K-points of the model in the fibre of the j-map above the printed j
//      (where the defining forms num, den of j do not both vanish), to compare with the printed coordinates.
// Run from this directory:  nice -n 10 magma -b N:=38 diag_points.m > logs/diag_38.log 2>&1
SetColumns(0);
if not assigned N then N := 38; elif Type(N) eq MonStgElt then N := StringToInteger(N); end if;
SetMemoryLimit(20*10^9);
load "os_modEqns_copy.m";
load "os19_data.m";
g := OSGenus[N];
n := Max([m : m in Divisors(N) | m lt N]);
X, Z, phi, jd, al, nd := modeqns(N, n);
eqs := DefiningEquations(X);
num := nd[1]; den := nd[2];
normalize := function(c)
    i := Max([k : k in [1..#c] | c[k] ne 0]);
    return [a/c[i] : a in c];
end function;
for p in OSPoints[N] do
    name, d, cf, jf, cmp, dropped := Explode(p);
    K := QuadraticField(d); t := K.1;
    c := [K!a : a in cf(t)];
    if #c eq g and &and[Evaluate(f, c) eq 0 : f in eqs] then continue; end if;
    printf "DIAG N=%o %o d=%o printed=%o\n", N, name, d, c;
    for s in [1, -1] do
        cs := [K!a : a in cf(s*t)];
        if #cs ne g then continue; end if;
        for pi in Sym(g) do
            cp := [cs[i^pi] : i in [1..g]];
            if &and[Evaluate(f, cp) eq 0 : f in eqs] then
                printf "PERM N=%o %o theta_sign=%o perm=%o point=%o\n", N, name, s, pi, cp;
            end if;
        end for;
    end for;
    jp := K!jf(t);
    XK := ChangeRing(X, K);
    RK := CoordinateRing(AmbientSpace(XK));
    S := Scheme(XK, [Evaluate(num, [RK.i : i in [1..g]]) - jp*Evaluate(den, [RK.i : i in [1..g]])]);
    pts := Points(S);
    for P in pts do
        q := normalize(Eltseq(P));
        base := Evaluate(den, q) eq 0;
        rat := &and[a in Rationals() : a in q];
        jq := "";
        if base and not rat then
            KXK := FunctionField(XK);
            gens := [KXK!(RK.i/RK.g) : i in [1..g-1]] cat [KXK!1];
            jK := Evaluate(ChangeRing(num, K), gens)/Evaluate(ChangeRing(den, K), gens);
            pl := Place(XK!q);
            jq := Valuation(jK, pl) lt 0 select "CUSP" else Sprint(Evaluate(jK, pl));
        end if;
        printf "FIBRE N=%o j=%o point=%o rational=%o base_locus=%o j_at_base_point=%o\n", N, jp, q, rat, base, jq;
    end for;
end for;
printf "DIAG_DONE N=%o\n", N;
quit;
