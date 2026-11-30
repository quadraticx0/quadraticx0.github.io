SetColumns(0);
// NV23 checks: quotient elliptic curves printed in Najman-Vukorepa (arXiv 2112.03226v2, Section 9), and CM discriminants.
D := CremonaDatabase();
curves := [
 <"X0(60)/w15", [0,1,0,-1,0]>,
 <"X0+(79)", [1,1,1,-2,0]>,
 <"X0+(83)", [1,1,1,1,0]>,
 <"X0+(89)", [-19,-89,-1,-10,0]>,
 <"X0+(101)", [0,1,1,-1,-1]>,
 <"X0+(131)", [0,-1,1,1,0]>
];
for c in curves do
  E := EllipticCurve(c[2]);
  M := MinimalModel(E);
  r, exact := Rank(E);
  printf "CURVE %o: ainv %o conductor %o cremona %o minimal %o rank %o (exact %o) torsion %o\n",
    c[1], c[2], Conductor(E), CremonaReference(D, E), aInvariants(M), r, exact, Invariants(TorsionSubgroup(E));
end for;
// Erratum 3: on y^2 = x^3 + x^2 - x, order of (1,-1) and of (-1,1)
E60 := EllipticCurve([0,1,0,-1,0]);
printf "ORDER (1,-1) on X0(60)/w15: %o\n", Order(E60![1,-1]);
printf "ORDER (-1,1) on X0(60)/w15: %o\n", Order(E60![-1,1]);
// generators of X0+(p)(Q) given in the paper
for t in [<[1,1,1,-2,0],[0,0]>, <[1,1,1,1,0],[0,0]>, <[-19,-89,-1,-10,0],[0,0]>, <[0,1,1,-1,-1],[-1,0]>, <[0,-1,1,1,0],[0,0]>] do
  E := EllipticCurve(t[1]); P := E!t[2];
  G, m := MordellWeilGroup(E);
  g := m(G.1);
  printf "MW %o: group %o ; generator %o ; Q_C = %o ; Q_C = +-generator: %o\n", t[1], Invariants(G), g, t[2], P eq g or P eq -g;
end for;
// other quotients named in the proof of Thm 3.2 (LMFDB labels 62.a4, 69.a2, 94.a2, 92.b2): rank and #E(Q)
// CM discriminants
for j in [0, 54000, -32768, -3375, 16581375, -884736] do
  E := EllipticCurveWithjInvariant(j);
  b, d := HasComplexMultiplication(E);
  printf "CM j=%o: %o %o\n", j, b, d;
end for;
quit;
