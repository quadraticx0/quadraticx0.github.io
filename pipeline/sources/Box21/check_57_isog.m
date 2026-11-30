// Independent check of the j-invariants of the non-CM points of X_0(57) (Box, table in Sec. 4.4):
// j is the j-invariant of a K-point of X_0(57) (j not 0, 1728) iff Phi_3(j,Y) and Phi_19(j,Y) both have a root in K.
// Tests the printed j's and, for P_2, the value recomputed through the function field (check_57P2.log).
// Run from ~/quadraticx0_web/pipeline/work/staging/Box21:  nice -n 10 magma -b check_57_isog.m > logs/check_57_isog.log 2>&1
SetColumns(0);
Phi3 := ClassicalModularPolynomial(3);
Phi19 := ClassicalModularPolynomial(19);
test := function(K, J)
    R<Y> := PolynomialRing(K);
    r3 := [ r[1] : r in Roots(R!Evaluate(Phi3, [J, Y])) ];
    r19 := [ r[1] : r in Roots(R!Evaluate(Phi19, [J, Y])) ];
    return #r3, #r19;
end function;
K<t> := QuadraticField(-23);
L<s> := QuadraticField(13);
cases := [* <"P_1 printed", K, (343*t + 4021)/4>,
           <"P_2 printed", K, (402878*t + 2212325)/32>,
           <"P_2 via function field", K, (-201439*t - 1008947)/16>,
           <"P_3 printed", K, (152503825515346075337*t - 1518681643605456439979)/288230376151711744>,
           <"P_4 printed", K, (-56278625425021601*t - 102516814328210867)/1048576>,
           <"P_11 printed", L, (3387888351672962316333*s - 12215205167504087643323)/2>,
           <"P_12 printed", L, (-17787*s - 61763)/2> *];
for c in cases do
    n3, n19 := test(c[2], c[3]);
    printf "ISOG57 %o: roots of Phi_3(j,Y) in K: %o, roots of Phi_19(j,Y) in K: %o\n", c[1], n3, n19;
end for;
printf "DONE\n";
quit;
