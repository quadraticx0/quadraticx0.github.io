// X_0(37), Section 5 of Box (arXiv:1906.05206v3): j-invariants of the two quadratic points named in the text
// (P_1 over Q(sqrt(-3)) and R over Q(sqrt(37))), as in Box's X037.m.
// Run from ~/quadraticx0_web/pipeline/work/staging/Box21:  nice -n 10 magma -b check_37.m > logs/check_37.log 2>&1
SetColumns(0);
X37 := SmallModularCurve(37);
X, m := SimplifiedModel(X37);
printf "MODEL X_0(37): %o\n", X;
P2<x,y,z> := AmbientSpace(X);
w := iso<X->X | [x,y,x-z],[x,y,x-z]>;
assert w eq Inverse(m)*AtkinLehnerInvolution(X37,37,37)*m;
i := iso<X->X | [x,-y,z],[x,-y,z]>;
jf := jFunction(X37, 37);
Km3<s> := QuadraticField(-3);
K37<r> := QuadraticField(37);
pts := [* <"P_1", Km3, X(Km3)![1/2*(s+1), -1, 1], -3>, <"R", K37, X(K37)![2, 2*r, 1], 37> *];
for t in pts do
    K := t[2]; P := t[3]; d := t[4];
    th := K.1;
    sig := hom<K -> K | -th>;
    Pc := X(K)![sig(c) : c in Eltseq(P)];
    jP := Evaluate(jf, Inverse(m)(P));
    jP := K!jP;
    tf, D := HasComplexMultiplication(EllipticCurveWithjInvariant(jP));
    printf "POINT N=37 %o d=%o j=[%o + (%o)*sqrt(%o)] CM=%o w37(P)=P^sigma:%o w37(P)=P:%o hyp(P)=P^sigma:%o\n",
        t[1], d, Eltseq(jP)[1], Eltseq(jP)[2], d, tf select D else "NO", w(P) eq Pc, w(P) eq P, i(P) eq Pc;
end for;
C, rho := CurveQuotient(AutomorphismGroup(X, [w]));
E := EllipticCurve(C, rho(X![1,1,0]));
printf "QUOTIENT N=37 w_37 Cremona=%o rank=%o\n", CremonaReference(MinimalModel(E)), Rank(E);
E2c, pi := CurveQuotient(AutomorphismGroup(X, [Expand(i*w)]));
E2 := EllipticCurve(E2c, pi(X![1,1,0]));
printf "QUOTIENT N=37 hyp*w_37 Cremona=%o rank=%o\n", CremonaReference(MinimalModel(E2)), Rank(E2);
printf "DONE\n";
quit;
