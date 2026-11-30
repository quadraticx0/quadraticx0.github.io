SetColumns(0);
// Extra checks for the BN15 extraction (see notes.md). Run: magma -b extra_checks.m < /dev/null
Q := Rationals();
Px<x> := PolynomialRing(Q);

// (b) published version (= arXiv v1-v2; also v3-v5), Table 2 (X_0(23)): three CM points with RATIONAL x
C := SmallModularCurve(23);
K<w> := QuadraticField(-7); CK := ChangeRing(C, K);
for t in [<K!0, (1/2)*(w+1), "P5(pub)">, <K!2, (1/2)*(5*w+11), "P6(pub)">] do
  on := IsPoint(CK, [t[1], t[2], 1]);
  P := CK![t[1], t[2], 1]; j := jInvariant(P, 23);
  b, D := HasComplexMultiplication(EllipticCurveWithjInvariant(j));
  printf "PUB23 %o d=-7 x=%o y=%o on=%o j=%o jseq=%o cm=%o\n", t[3], t[1], t[2], on, j, Eltseq(j), D;
end for;
K<w> := QuadraticField(-11); CK := ChangeRing(C, K);
P := CK![K!1, (1/2)*(w+3), 1]; j := jInvariant(P, 23);
b, D := HasComplexMultiplication(EllipticCurveWithjInvariant(j));
printf "PUB23 P9(pub) d=-11 x=1 y=(w+3)/2 on=true j=%o jseq=%o cm=%o\n", j, Eltseq(j), D;

// (c) published version, Table 5 (X_0(29)): P2 printed as (w - 1, w - 1)
C := SmallModularCurve(29);
K<w> := QuadraticField(-1); CK := ChangeRing(C, K);
printf "PUB29 P2 (w-1,w-1) on=%o ; v7 (w-1,-1) on=%o\n", IsPoint(CK, [w-1, w-1, 1]), IsPoint(CK, [w-1, K!-1, 1]);

// (d) X_0(39) P_3: the tex reads \frac 1 32(-21w+7); under TeX rules that typesets as (1/3)*2*(-21w+7)
C := SmallModularCurve(39);
K<w> := QuadraticField(-7); CK := ChangeRing(C, K);
xx := (1/4)*(-w+3);
printf "N39 P3 y=(1/32)(-21w+7) on=%o ; y=(2/3)(-21w+7) on=%o\n", IsPoint(CK, [xx, (1/32)*(-21*w+7), 1]), IsPoint(CK, [xx, (2/3)*(-21*w+7), 1]);

// (e) published Table 3 printed the X_0(23) model for X_0(26)
printf "N26 model (f,h): %o ; N23 model (f,h): %o\n", HyperellipticPolynomials(SmallModularCurve(26)), HyperellipticPolynomials(SmallModularCurve(23));

// (f) N = 48, independent of the modular-curve database: an elliptic curve with j = 287496 (CM by Z[2i])
//     has no cyclic 3-isogeny over Q(i), hence gives no Q(i)-point on X_0(48).
K<w> := QuadraticField(-1);
E := EllipticCurve([K | -11, -14]);
printf "N48 j(E)=%o ; 3-division polynomial factorisation over Q(i): %o\n", jInvariant(E), Factorization(DivisionPolynomial(E, 3));
// also over Q(i) for any twist: the x-coordinates of 3-torsion of a quadratic twist are scalar multiples, so irreducibility persists.
// The paper's model of X_0(48) is the simplified model of SmallModularCurve(48):
C := SmallModularCurve(48);
f, h := HyperellipticPolynomials(C);
printf "N48 4f+h^2 = %o\n", 4*f + h^2;
print "SEARCH_DONE";
quit;
