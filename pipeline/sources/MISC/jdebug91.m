// Debug: K-rational 7- and 13-isogenies of the Arul-Mueller j-invariants for X_0^+(91)
SetColumns(0);
F7 := ClassicalModularPolynomial(7); F13 := ClassicalModularPolynomial(13);
for d in [-87, 87] do
  K<t> := QuadraticField(d); R<X> := PolynomialRing(K);
  for jj in [<-270483906936119115236875, 6098504215856136863625, 14>, <-8366877442964720618049886816125, 32028251460268098916979319375, 92>] do
    j := (jj[1] + jj[2]*t)/2^jj[3];
    r7 := Roots(Evaluate(F7, [R!j, X])); r13 := Roots(Evaluate(F13, [R!j, X]));
    printf "DBG d=%o 2^%o: #K-roots Phi7=%o Phi13=%o; factor degrees Phi7=%o Phi13=%o\n", d, jj[3], #r7, #r13,
      [Degree(f[1]) : f in Factorization(Evaluate(F7, [R!j, X]))], [Degree(f[1]) : f in Factorization(Evaluate(F13, [R!j, X]))];
    if d eq -87 then
      P := Decomposition(K, 2);
      printf "DBG v_p(j) at primes above 2: %o; above 7: %o; above 13: %o\n", [Valuation(j, p[1]) : p in P], [Valuation(j, p[1]) : p in Decomposition(K,7)], [Valuation(j, p[1]) : p in Decomposition(K,13)];
    end if;
  end for;
end for;
quit;
