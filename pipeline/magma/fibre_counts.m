// Count the quadratic points of X_0(N) above given (K, j).
// Run from pipeline/magma with:  magma -b N:=58 Groups:=../work/groups_58.txt Q100:=/path/to/q100 fibre_counts.m
// Groups file: one line per (K, j): "d a b"  meaning K = Q(sqrt(d)), j = a + b*sqrt(d).
// Output lines (greppable):
//   GENUS N g
//   BASESCHEME N dim deg
//   FIBRE N d a b n_quadratic_K_points_above_j n_rational_points_above_j n_closed_quadratic_points n_base_points_examined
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

X := eqs_quos(N, []);
printf "GENUS %o %o\n", N, Genus(X);
jm, nd := jmap(X, N);
num := nd[1]; den := nd[2];
B := BaseScheme(jm);
printf "BASESCHEME %o %o %o\n", N, Dimension(B), Dimension(B) ge 0 select Degree(B) else 0;

lines := [ l : l in Split(Read(Groups), "\n") | #l gt 0 ];
for l in lines do
    s := Split(l, " ");
    d := StringToInteger(s[1]); a := StringToInteger(s[2]); b := StringToInteger(s[3]);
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
end for;
printf "DONE %o\n", N;
quit;
