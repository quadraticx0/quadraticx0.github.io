SetColumns(0);
// NV23: light independent check of the CM multiplicities for the levels where the paper gives only
// j-invariants (62, 69, 92), and of the table counts for 95, 119.
// For E/K with j(E) not 0, 1728, the K-points of X_0(N) above j(E) are the Gal(Kbar/K)-stable cyclic
// subgroups of order N; their number is the product over prime powers l^k || N of the number of
// K-rational cyclic subgroups of order l^k.
//  - odd prime l: a K-rational subgroup of order l has a kernel polynomial of degree (l-1)/2 over K,
//    a product of irreducible factors of the l-division polynomial over K; we print the factor degrees.
//  - l^k = 2: number of roots in K of the 2-division polynomial.
//  - l^k = 4: a cyclic subgroup <P> of order 4 is K-rational iff x(P) is in K (it is then {0,+-P,2P});
//    so we count the roots in K of the 4-division polynomial that are not roots of the 2-division polynomial.
// Parameter: lev (string) in {"62","69","92","95","119"}.
if not assigned lev then lev := "69"; end if;
R<t> := PolynomialRing(Rationals());
procedure oddl(E, l)
  K := BaseRing(E);
  t0 := Cputime();
  f := DivisionPolynomial(E, l);
  fac := Factorization(f);
  degs := Sort([Degree(a[1]) : a in fac]);
  printf "  l=%o: deg psi=%o, factor degrees over K: %o ; #factors of degree (l-1)/2=%o: %o  (%.1os)\n",
     l, Degree(f), degs, (l-1) div 2, #[d : d in degs | d eq (l-1) div 2], Cputime(t0);
end procedure;
procedure twoparts(E)
  K := BaseRing(E);
  f2 := DivisionPolynomial(E, 2);
  f4 := DivisionPolynomial(E, 4);
  r2 := [r[1] : r in Roots(f2)];
  r4 := [r[1] : r in Roots(f4) | Evaluate(f2, r[1]) ne 0];
  printf "  deg f2=%o, K-roots of f2: %o ; deg f4=%o, K-roots of f4 that are not 2-torsion: %o\n", Degree(f2), #r2, Degree(f4), #r4;
end procedure;
case lev:
  when "69":
    K<s> := NumberField(t^2+11);
    E := ChangeRing(EllipticCurveWithjInvariant(-32768), K);
    printf "LEVEL 69, K=Q(sqrt(-11)), j=-32768:\n"; oddl(E,3); oddl(E,23);
  when "92":
    K<s> := NumberField(t^2+7);
    for j in [-3375, 16581375] do
      E := ChangeRing(EllipticCurveWithjInvariant(j), K);
      printf "LEVEL 92, K=Q(sqrt(-7)), j=%o:\n", j; twoparts(E); oddl(E,23);
    end for;
  when "62":
    K<s> := NumberField(t^2+3);
    E := ChangeRing(EllipticCurveWithjInvariant(54000), K);
    printf "LEVEL 62, K=Q(sqrt(-3)), j=54000:\n"; twoparts(E); oddl(E,31);
    E := ChangeRing(EllipticCurve([0,1]), K);
    printf "LEVEL 62, K=Q(sqrt(-3)), j=0 (model y^2=x^3+1; 31-part only, Aut(E)=mu_6 must be taken into account by hand):\n"; oddl(E,31);
  when "95":
    K<s> := NumberField(t^2+19);
    E := ChangeRing(EllipticCurveWithjInvariant(-884736), K);
    printf "LEVEL 95, K=Q(sqrt(-19)), j=-884736:\n"; oddl(E,5); oddl(E,19);
  when "119":
    K<s> := NumberField(t^2+19);
    E := ChangeRing(EllipticCurveWithjInvariant(-884736), K);
    printf "LEVEL 119, K=Q(sqrt(-19)), j=-884736:\n"; oddl(E,7); oddl(E,17);
end case;
printf "DONE %o\n", lev;
quit;
