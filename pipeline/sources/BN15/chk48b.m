SetColumns(0);
C := SmallModularCurve(48);
f, h := HyperellipticPolynomials(C);
K<w> := QuadraticField(-1);
CK := ChangeRing(C, K);
for yy in [K!3, K!-1] do
  P := CK![w, yy, 1];
  try
    j := jInvariant(P, 48);
    E := EllipticCurveWithjInvariant(j); b, D := HasComplexMultiplication(E);
    printf "PT48 x=w y=%o j=%o cm=%o\n", yy, j, D;
  catch e
    printf "PT48 x=w y=%o ERROR %o\n", yy, e`Object;
  end try;
end for;
// cusp places of X_0(48) with denominators 4 and 12 (each a degree-2 place over Q(i))
for dd in Divisors(48) do
  try
    cp := CuspPlaces(C, 48, dd);
    for pl in cp do
      printf "CUSP d=%o degree=%o point=%o\n", dd, Degree(pl), RepresentativePoint(pl);
    end for;
  catch e
    printf "CUSP d=%o ERROR %o\n", dd, e`Object;
  end try;
end for;
print "SEARCH_DONE";
quit;
