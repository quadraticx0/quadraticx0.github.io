// X_0(57), points over Q(sqrt(-23)) (Box, Sec. 4.4): the Atkin-Lehner images of P_1, and the j-invariants of the
// 3-, 19- and 57-isogenous curves of E_{P_1} (from the modular polynomials), compared with the j's of P_2, P_3, P_4.
// Run from ~/quadraticx0_web/pipeline/work/staging/Box21:  nice -n 10 magma -b check_57_orbit.m > logs/check_57_orbit.log 2>&1
SetColumns(0);
load "github_src/quadraticpoints/ozmansiksek.m";
X, Z, phi, j, al, jd := modeqns(57, 19);   // al = [w_3, w_19, w_57]
K<th> := QuadraticField(-23);
sig := hom<K -> K | -th>;
P1 := X(K)![ 1/32*(-11*th + 47), 1/16*(-7*th + 43), 1/8*(th - 5), 1/4*(-th + 9), 1 ];
P2 := X(K)![ 1/2*(th - 3), 1/2*(th + 3), 1, 1, 0 ];
P3 := X(K)![ 1/2*(-th + 3), -th + 2, -1, 1/2*(-th + 1), 1 ];
P4 := X(K)![ 1/8*(th - 1), 1/8*(th + 11), 1/4*(-th - 1), 1/8*(th + 15), 1 ];
Ps := [P1, P2, P3, P4];
conj := func<P | X(K)![ sig(c) : c in Eltseq(P) ]>;
for i in [1..3] do
    M := al[i];
    c := Eltseq(P1);
    wP := X(K)![ &+[ M[r][k]*c[k] : k in [1..5] ] : r in [1..5] ];
    hit := [ Sprintf("P_%o%o", k, wP eq Ps[k] select "" else "^sigma") : k in [1..4] | wP eq Ps[k] or wP eq conj(Ps[k]) ];
    printf "ORBIT57 w_%o(P_1) = %o\n", [3,19,57][i], hit;
end for;
j1 := (343*th + 4021)/4;
R<Y> := PolynomialRing(K);
y3 := [ r[1] : r in Roots(R!Evaluate(ClassicalModularPolynomial(3), [j1, Y])) ];
y19 := [ r[1] : r in Roots(R!Evaluate(ClassicalModularPolynomial(19), [j1, Y])) ];
y57 := [ r[1] : r in Roots(R!Evaluate(ClassicalModularPolynomial(19), [y3[1], Y])) ];
printf "ORBIT57 j(E_1/C_3) = %o\nORBIT57 j(E_1/C_19) = %o\nORBIT57 j(E_1/C_57) candidates = %o\n", y3, y19, y57;
printf "ORBIT57 printed j(P_2) = %o, conj %o\n", (402878*th + 2212325)/32, (-402878*th + 2212325)/32;
printf "ORBIT57 recomputed j(P_2) = %o, conj %o\n", (-201439*th - 1008947)/16, (201439*th - 1008947)/16;
printf "ORBIT57 printed j(P_3) = %o\n", (152503825515346075337*th - 1518681643605456439979)/288230376151711744;
printf "ORBIT57 printed j(P_4) = %o\n", (-56278625425021601*th - 102516814328210867)/1048576;
printf "DONE\n";
quit;
