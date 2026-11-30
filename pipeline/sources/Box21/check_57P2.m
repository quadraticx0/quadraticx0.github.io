// X_0(57), P_2 of Box's table lies in the base locus of the j-map equations num/den (x_4 = 0), so check_level.m
// evaluated j through the function field, whose value lives in a residue field Magma presents differently.
// Compare its minimal polynomial over Q (by coefficients) with that of the printed j.
// Run from ~/quadraticx0_web/pipeline/work/staging/Box21:  nice -n 10 magma -b check_57P2.m > logs/check_57P2.log 2>&1
SetColumns(0);
load "github_src/quadraticpoints/ozmansiksek.m";
X, Z, phi, j, al, jd := modeqns(57, 19);
K<th> := QuadraticField(-23);
P := X(K)![ 1/2*(th - 3), 1/2*(th + 3), 1, 1, 0 ];
jv := j(P);
F := Parent(jv);
printf "residue field: %o, defining polynomial %o\n", F, DefiningPolynomial(F);
jpr := (402878*th + 2212325)/32;
mpc := [ Rationals()!c : c in Coefficients(MinimalPolynomial(jv)) ];
mpp := [ Rationals()!c : c in Coefficients(MinimalPolynomial(jpr)) ];
printf "CHECK57P2 minpoly(j computed) = %o\n", mpc;
printf "CHECK57P2 minpoly(j printed)  = %o\n", mpp;
printf "CHECK57P2 equal=%o\n", mpc eq mpp;
tf, iso := IsIsomorphic(F, K);
printf "CHECK57P2 image of computed j in Q(sqrt(-23)) = %o ; printed = %o or conjugate %o\n", iso(jv), jpr, (-402878*th + 2212325)/32;
quit;
