// Labels and ranks of the elliptic quotients printed by Box (arXiv:1906.05206v3, Section 4 and 5).
// Run from ~/quadraticx0_web/pipeline/work/staging/Box21:  nice -n 10 magma -b check_curves.m > logs/check_curves.log 2>&1
SetColumns(0);
curves := [* <"X_0(37)/w_37", [0,0,1,-1,0]>,          // y^2 + y = x^3 - x
             <"X_0(37)/(hyp*w_37)", [0,1,1,-23,-50]>, // y^2 + y = x^3 + x^2 - 23x - 50
             <"X_0(43)/w_43", [0,1,1,0,0]>,           // y^2 + y = x^3 + x^2
             <"X_0(53)/w_53", [1,-1,1,0,0]>,          // y^2 + xy + y = x^3 - x^2
             <"X_0(61)/w_61", [1,6,0,11,6]>,          // y^2 + xy = x^3 + 6x^2 + 11x + 6
             <"X_0(57)/<w_3,w_19>", [0,-1,1,-2,2]>,   // y^2 + y = x^3 - x^2 - 2x + 2
             <"X_0(65)/w_65", [1,0,0,-1,0]> *];       // y^2 + xy = x^3 - x
for t in curves do
    E := EllipticCurve(t[2]);
    r, exact := Rank(E);
    printf "CURVE %o ainvs=%o conductor=%o Cremona=%o rank=%o (proved=%o) torsion=%o\n",
        t[1], t[2], Conductor(E), CremonaReference(MinimalModel(E)), r, exact, Invariants(TorsionSubgroup(E));
end for;
printf "DONE\n";
quit;
