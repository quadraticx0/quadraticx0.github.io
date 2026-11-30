// The two exceptional points of X_0^+(91) with Galbraith's (JTNB 2002, p. 216) j-invariants:
// each j should admit a K-rational 7-isogeny followed by a K-rational 13-isogeny ending at its conjugate.
SetColumns(0);
F7 := ClassicalModularPolynomial(7); F13 := ClassicalModularPolynomial(13);
K<t> := QuadraticField(-87); R<X> := PolynomialRing(K);
for jj in [<-27048390693611915236875, 6098504215856136863625, 14>, <8366877442964720618049886816125, 32028251460268098916979319375, 92>] do
    j := (jj[1] + jj[2]*t)/2^jj[3];
    js := Conjugate(j);
    r7 := [r[1] : r in Roots(Evaluate(F7, [R!j, X]))];
    ok := exists{ r : r in r7 | Evaluate(F13, [r, js]) eq 0 };
    r13 := [r[1] : r in Roots(Evaluate(F13, [R!j, X]))];
    ok2 := exists{ r : r in r13 | Evaluate(F7, [r, js]) eq 0 };
    printf "GAL91 j=(%o + %o*sqrt(-87))/2^%o: #K-roots Phi7=%o Phi13=%o; 7-then-13 reaches conj=%o; 13-then-7 reaches conj=%o; j integral=%o (so non-CM if false)\n", jj[1], jj[2], jj[3], #r7, #r13, ok, ok2, IsIntegral(j);
end for;
quit;
