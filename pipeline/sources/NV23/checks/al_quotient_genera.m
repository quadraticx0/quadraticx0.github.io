SetColumns(0);
// NV23: genera of all Atkin-Lehner quotients X_0(N)/w_d for the 12 levels (dim of the +1 eigenspace of w_d on
// S_2(Gamma_0(N))), and for the genus-1 quotients the analytic rank of the corresponding newform
// (the +1 eigenspace is then spanned by one rational newform).
for N in [60, 62, 69, 79, 83, 89, 92, 94, 95, 101, 119, 131] do
  M := CuspidalSubspace(ModularSymbols(N, 2, 1));
  for d in [q : q in Divisors(N) | q gt 1 and GCD(q, N div q) eq 1] do
    W := AtkinLehner(M, d);
    g := Dimension(Kernel(W - 1));
    s := "";
    if g eq 1 then
      // find the 1-dimensional rational newform factor (possibly old) in the +1 eigenspace
      for A in NewformDecomposition(M) do
        if Dimension(A) eq 1 then
          WA := AtkinLehner(A, d);
          if WA eq IdentityMatrix(Rationals(), 1) then
            E := EllipticCurve(A);
            s cat:= Sprintf(" [+1 piece: level %o, curve %o, analytic rank %o]", Level(A), CremonaReference(CremonaDatabase(), E), AnalyticRank(E));
          end if;
        end if;
      end for;
    end if;
    printf "N=%o g=%o w_%o: genus of quotient %o%o\n", N, Dimension(M), d, g, s;
  end for;
end for;
quit;
