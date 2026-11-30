// j-invariant checks for the MISC staging rows (N = 77, 91, 125, 169).
// Run: nice -n 10 magma -b jchecks.m
SetColumns(0);
SetMemoryLimit(4*10^9);
// 1. CM discriminants of the rational j-invariants in the tables
for t in [<-884736,-19>, <-3375,-7>, <16581375,-28>, <287496,-16>, <-32768,-11>, <1728,-4>,
          <54000,-12>, <0,-3>, <-12288000,-27>, <-884736000,-43>] do
    b, D := HasComplexMultiplication(EllipticCurveWithjInvariant(t[1]));
    printf "CM j=%o printed=%o magma=%o %o ok=%o\n", t[1], t[2], b, D, b and D eq t[2];
end for;

// 2. The w_91-fixed CM point of Vukorepa over Q(sqrt 13): j is a root of H_{-91}
H := HilbertClassPolynomial(-91);
printf "H91 %o classno=%o\n", H, ClassNumber(-91);
K13<r13> := QuadraticField(13);
rts := Roots(ChangeRing(H, K13));
for r in rts do s := Eltseq(r[1]); printf "H91ROOT a=%o b=%o (j = a + b*sqrt(13))\n", s[1], s[2]; end for;

// 3. j_509 on X_0(125) (BNP): K-rational cyclic 125-isogeny from E to E^sigma, via a non-backtracking
//    chain of three K-rational 5-isogenies (Phi_5), for the sign printed in arXiv v3 and in arXiv v2.
F5 := ClassicalModularPolynomial(5);
chain := function(K, j, ps)
    // ps = sequence of primes; returns the set of j' reachable by a non-backtracking chain of K-rational
    // isogenies of degrees ps[1], ps[2], ... (all roots counted once; adequate for non-CM j).
    R<X> := PolynomialRing(K);
    cur := [<j, K!0, false>];  // <current j, previous j, has previous>
    for p in ps do
        F := ClassicalModularPolynomial(p);
        new := [];
        for c in cur do
            f := Evaluate(F, [R!c[1], X]);
            for r in Roots(f) do
                if c[3] and r[1] eq c[2] and #ps gt 0 and p eq ps[1] then continue; end if;
                Append(~new, <r[1], c[1], true>);
            end for;
        end for;
        cur := new;
    end for;
    return [c[1] : c in cur];
end function;
K509<s> := QuadraticField(509);
A := -2140988208276499951039156514868631437312; B := 94897633897841092841200334676012564480;
for sgn in [1, -1] do
    j := (sgn*A + B*s)/11^5;
    js := Conjugate(j);
    ends := chain(K509, j, [5,5,5]);
    printf "J509 numerator_sign=%o integral=%o reaches_conjugate=%o n_endpoints=%o\n", sgn eq 1 select "-(v3)" else "+(v2)", IsIntegral(j), js in ends, #ends;
end for;

// 4. The two exceptional points on X_0^+(91) (Arul-Mueller Thm 1.2 / Galbraith 2002) over Q(sqrt -87):
//    a K-rational 7-isogeny followed by a K-rational 13-isogeny from E to E^sigma (cyclic, degree 91).
K87<t> := QuadraticField(-87);
for jj in [<-270483906936119115236875, 6098504215856136863625, 14>, <-8366877442964720618049886816125, 32028251460268098916979319375, 92>] do
    j := (jj[1] + jj[2]*t)/2^jj[3];
    js := Conjugate(j);
    e713 := chain(K87, j, [7,13]);
    e137 := chain(K87, j, [13,7]);
    printf "J91 2^%o: integral=%o via7then13=%o via13then7=%o\n", jj[3], IsIntegral(j), js in e713, js in e137;
    // also the field Q(j) is Q(sqrt -87)
    printf "J91 2^%o: minpoly=%o\n", jj[3], MinimalPolynomial(j);
end for;
// sanity check of the chain test on a known CM point of X_0(91): j = 0 is not usable (extra automorphisms);
// use j = 54000 (D = -12) over Q(sqrt -3): E with CM by Z[sqrt -3] has K-rational 7- and 13-isogenies to curves with the same j.
K3<u> := QuadraticField(-3);
printf "SANITY 54000 via7then13 reaches 54000: %o\n", (K3!54000) in chain(K3, K3!54000, [7,13]);
quit;
