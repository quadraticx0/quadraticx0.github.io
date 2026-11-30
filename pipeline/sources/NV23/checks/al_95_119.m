// NV23: check the printed points of X_0(95), X_0(119) lie on the printed models, and the action of the
// diagonal involution of the printed models on them; identify that involution by the genus of the quotient.
load "models_95_119.m";
SetColumns(0);
K<th> := NumberField(t^2 + 19);
// --- level 95
X95 := Scheme(P95, eqs95);
P1_95 := [1/14*(-th-17), 1/7*(th-11), 1/7*(th+3), 1/7*(th-4), 1/14*(th+3), 1, 0, 0, 0];
printf "95: P_1 on printed model: %o\n", &and[Evaluate(e, P1_95) eq 0 : e in eqs95];
R95 := CoordinateRing(P95); iota95 := [ (i le 6 select -1 else 1)*R95.i : i in [1..9]];
inv95 := &and[ (ev eq e) or (ev eq -e) where ev := Evaluate(e, iota95) : e in eqs95];
printf "95: x0..x5 -> -x0..-x5 maps each printed equation to +-itself: %o\n", inv95;
img := [ (i le 6 select -1 else 1)*P1_95[i] : i in [1..9]];
printf "95: iota(P_1) = P_1 (projectively, here literally up to sign -1): %o\n", [-c : c in img] eq P1_95 or img eq P1_95;
// --- level 119
X119 := Scheme(P119, eqs119);
P1_119 := [1/7*(-2*th+1), 0, 1/7*(th-4), 1/14*(3*th-19), 1/7*(th+3), 1/14*(th-11), 1/14*(th+3), -2, 2, -1, 1];
P2_119 := [1/7*(-2*th+1), 0, 1/7*(th-4), 1/14*(3*th-19), 1/7*(th+3), 1/14*(th-11), 1/14*(th+3), 2, -2, 1, -1];
printf "119: P_1 on printed model: %o ; P_2 on printed model: %o\n", &and[Evaluate(e, P1_119) eq 0 : e in eqs119], &and[Evaluate(e, P2_119) eq 0 : e in eqs119];
R119 := CoordinateRing(P119); iota119 := [ (i le 7 select -1 else 1)*R119.i : i in [1..11]];
inv119 := &and[ (ev eq e) or (ev eq -e) where ev := Evaluate(e, iota119) : e in eqs119];
printf "119: x0..x6 -> -x0..-x6 maps each printed equation to +-itself: %o\n", inv119;
img := [ (i le 7 select -1 else 1)*P1_119[i] : i in [1..11]];
printf "119: iota(P_1) = P_2 (projectively, up to the scalar -1): %o\n", [-c : c in img] eq P2_119;
conj := func<v | [ Conjugate(c, 2) : c in v ]>;
// sigma: th -> -th
sig := hom<K -> K | -th>;
P1s := [sig(c) : c in P1_119];
printf "119: P_1^sigma eq P_2 (projectively)? %o\n", exists{ l : l in [1,-1] | [l*c : c in P1s] eq P2_119 } or (P1s[8] ne 0 and [c/P1s[8]*P2_119[8] : c in P1s] eq P2_119);
// --- genera of the Atkin-Lehner quotients = dim of the +1 eigenspace of w_d on S_2(Gamma_0(N))
for N in [95, 119] do
  M := CuspidalSubspace(ModularSymbols(N, 2, 1));
  for d in [q : q in Divisors(N) | q gt 1 and GCD(q, N div q) eq 1] do
    W := AtkinLehner(M, d);
    printf "N=%o: dim S_2=%o, w_%o: dim(+1)=%o dim(-1)=%o\n", N, Dimension(M), d, Dimension(Kernel(W - 1)), Dimension(Kernel(W + 1));
  end for;
end for;
quit;
