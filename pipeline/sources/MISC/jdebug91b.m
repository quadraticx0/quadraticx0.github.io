// Which sign of the rational part makes the Galbraith / Arul-Mueller j-invariants points of X_0(91)(K)?
SetColumns(0);
F7 := ClassicalModularPolynomial(7); F13 := ClassicalModularPolynomial(13);
K<t> := QuadraticField(-87); R<X> := PolynomialRing(K);
for jj in [<270483906936119115236875, 6098504215856136863625, 14>, <8366877442964720618049886816125, 32028251460268098916979319375, 92>] do
  for s in [1, -1] do
    j := (s*jj[1] + jj[2]*t)/2^jj[3];
    js := Conjugate(j);
    r7 := [r[1] : r in Roots(Evaluate(F7, [R!j, X]))];
    ok := exists{ r : r in r7 | Evaluate(F13, [r, js]) eq 0 };
    r13 := [r[1] : r in Roots(Evaluate(F13, [R!j, X]))];
    ok2 := exists{ r : r in r13 | Evaluate(F7, [r, js]) eq 0 };
    printf "SIGN 2^%o rational_part=%o%o: #K-roots Phi7=%o Phi13=%o; 7-then-13 reaches conj=%o; 13-then-7 reaches conj=%o\n", jj[3], s eq 1 select "+" else "-", jj[1], #r7, #r13, ok, ok2;
  end for;
end for;
quit;
