// Count the quadratic points of X_0(N) above given (K, j).
// Run from pipeline/magma with:  magma -b N:=58 Groups:=../work/groups_58.txt Q100:=/path/to/q100 fibre_counts.m
// Groups file: one line per (K, j): "d a b"  meaning K = Q(sqrt(d)), j = a + b*sqrt(d), a and b rational
//   (written as integers or p/q).
// Optional Families:="hyp,w43" : the infinite families of quadratic points on X_0(N), as the hyperelliptic
//   involution ("hyp", on the hyperelliptic models of SmallModularCurve) and Atkin-Lehner involutions w_d
//   whose quotient is P^1 or an elliptic curve of positive rank.  A K-point P is a fibre of the quotient by
//   such an involution iota iff iota(P) = P^sigma; those points are counted separately and excluded.
// Output lines (greppable):
//   GENUS N g
//   BASESCHEME N dim deg
//   FIBRE N d a b n_quadratic_K_points_above_j n_rational_points_above_j n_closed_quadratic_points n_base_points_examined
//   ISOLATED N d a b n_closed_quadratic_points_not_in_a_family n_closed_quadratic_points_in_a_family
//   DONE N
SetColumns(0);
if not assigned N then N := "58"; end if;
N := StringToInteger(N);
if not assigned MemGB then MemGB := "8"; end if;
SetMemoryLimit(StringToInteger(MemGB)*10^9);
olddir := GetCurrentDirectory();
ChangeDirectory(Q100);
load "models_and_maps.m";
ChangeDirectory(olddir);

X, ws := eqs_quos(N, []);
al_inds := [ m : m in Divisors(N) | GCD(m, N div m) eq 1 and m gt 1 ];
if not assigned Families then Families := ""; end if;
fams := [ f : f in Split(Families, ",") | #f gt 0 ];
hypinv := 0;  // assigned so that infam below compiles when there is no hyperelliptic family
if "hyp" in fams then hypinv := HyperellipticInvolution(X); end if;
printf "GENUS %o %o\n", N, Genus(X);
jm, nd := jmap(X, N);
num := nd[1]; den := nd[2];
B := BaseScheme(jm);
printf "BASESCHEME %o %o %o\n", N, Dimension(B), Dimension(B) ge 0 select Degree(B) else 0;

lines := [ l : l in Split(Read(Groups), "\n") | #l gt 0 ];
for l in lines do
    s := Split(l, " ");
    d := StringToInteger(s[1]); a := Rationals()!eval s[2]; b := Rationals()!eval s[3];
    K<r> := QuadraticField(d);
    assert r^2 eq d;
    jinv := K!a + b*r;
    XK := BaseChange(X, K);
    R := CoordinateRing(AmbientSpace(XK));
    numK := R!num; denK := R!den;
    // Every point P with j(P) = jinv satisfies num(P) - jinv*den(P) = 0, so the fibre lies in Z.
    // Points of Z with den(P) <> 0 are in the fibre.  Points with num(P) = den(P) = 0 are base points of
    // this pair of forms; there we evaluate the j-map itself (Magma uses other defining equations).
    Z := Scheme(XK, numK - jinv*denK);
    jK := map< XK -> ProjectiveSpace(K, 1) | [numK, denK] >;
    pts := [];
    nbase := 0;
    for P in Points(Z) do
        c := Eltseq(P);
        if Evaluate(denK, c) ne 0 then
            Append(~pts, P);
        else
            nbase +:= 1;
            // j at a base point.  Magma 2.30 sometimes fails here ("Invalid embedding") for one of two
            // conjugate points while succeeding for the other, so fall back to j(P) = sigma(j(P^sigma)).
            ok := false;
            try
                jP := jm(X(K) ! c);
                jv := jP[2] ne 0 select jP[1]/jP[2] else Infinity();
                ok := true;
            catch e
                ok := false;
            end try;
            if not ok then
                try
                    jP := jm(X(K) ! [Conjugate(x) : x in c]);
                    jv := jP[2] ne 0 select Conjugate(jP[1]/jP[2]) else Infinity();
                    ok := true;
                    printf "NOTE %o base point %o: j evaluated at the conjugate point\n", N, c;
                catch e
                    printf "UNDETERMINED %o base point %o\n", N, c;
                end try;
            end if;
            if ok and jv cmpeq jinv then Append(~pts, P); end if;
        end if;
    end for;
    isrational := function(P)
        c := Eltseq(P);
        i := [k : k in [1..#c] | c[k] ne 0][1];
        c := [x/c[i] : x in c];
        return &and[ x in Rationals() : x in c ];
    end function;
    nrat := #[P : P in pts | isrational(P)];
    nquad := #pts - nrat;
    // closed quadratic points with j in {jinv, conjugate of jinv}: if jinv is rational both conjugate
    // K-points lie above jinv, otherwise exactly one of them does
    if b eq 0 then
        assert nquad mod 2 eq 0;
        nclosed := nquad div 2;
    else
        assert nrat eq 0;
        nclosed := nquad;
    end if;
    printf "FIBRE %o %o %o %o %o %o %o %o\n", N, d, a, b, nquad, nrat, nclosed, nbase;
    // which of the quadratic K-points above j lie in an infinite family
    conjpt := func< P | XK ! [ Conjugate(x) : x in Eltseq(P) ] >;
    infam := function(P)
        Pc := conjpt(P);
        for f in fams do
            if f eq "hyp" then
                iota := hypinv;
            else
                iota := ws[Index(al_inds, StringToInteger(f[2..#f]))];
            end if;
            if XK ! Eltseq(iota(X(K) ! Eltseq(P))) eq Pc then return true; end if;
        end for;
        return false;
    end function;
    qpts := [ P : P in pts | not isrational(P) ];
    nfam := #[ P : P in qpts | infam(P) ];
    niso := #qpts - nfam;
    if b eq 0 then
        assert nfam mod 2 eq 0 and niso mod 2 eq 0;
        printf "ISOLATED %o %o %o %o %o %o\n", N, d, a, b, niso div 2, nfam div 2;
    else
        printf "ISOLATED %o %o %o %o %o %o\n", N, d, a, b, niso, nfam;
    end if;
end for;
printf "DONE %o\n", N;
quit;
