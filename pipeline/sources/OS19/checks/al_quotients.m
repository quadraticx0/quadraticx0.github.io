// Genus of X_0(N)/w_d for the Ozman-Siksek levels, and for elliptic quotients the isogeny class
// (matched by a_p, p not dividing N, against Cremona's database) and its rank.
// Also the analytic rank of J_0(N) (sum over newform factors, with multiplicity) as a sanity check.
// Run from this directory:  nice -n 10 magma -b al_quotients.m > logs/al_quotients.log 2>&1
SetColumns(0);
Levels := [34, 38, 42, 44, 45, 51, 52, 54, 55, 56, 63, 64, 72, 75, 81];
D := CremonaDatabase();
for N in Levels do
    S := CuspForms(N);
    g := Dimension(S);
    alind := [ m : m in Divisors(N) | GCD(m, N div m) eq 1 and m gt 1];
    for m in alind do
        W := AtkinLehnerOperator(S, m);
        V := Kernel(W - 1);   // row vectors v with v*W = v
        gq := Dimension(V);
        info := "";
        if gq eq 1 then
            // the invariant form, as q-expansion, from the basis of S
            v := Basis(V)[1];
            prec := 60;
            f := &+[v[i]*qExpansion(S.i, prec) : i in [1..g]];
            // normalise so that the first nonzero coefficient is 1
            c := [Coefficient(f, k) : k in [1..prec-1]];
            i0 := Min([k : k in [1..#c] | c[k] ne 0]);
            ps := [p : p in PrimesUpTo(prec-1) | N mod p ne 0];
            found := [];
            for M in [M : M in Divisors(N) | M ge 11] do
                for E in EllipticCurves(D, M) do
                    if &and[TraceOfFrobenius(E, p) * c[i0] eq c[i0*p] : p in ps | i0*p le #c] then
                        Append(~found, <M, CremonaReference(E), Rank(E)>);
                    end if;
                end for;
            end for;
            info := Sprintf("matches(by a_p, p!|N)=%o", found);
        end if;
        printf "ALQ N=%o g=%o w_%o quotient_genus=%o %o\n", N, g, m, gq, info;
    end for;
    // L(A,1)/Omega_A (exact, LRatio) for each simple factor A of J_0(N); nonzero means rank 0 (Kolyvagin-Logachev)
    J := JZero(N);
    ranks := [];
    for A in Decomposition(J) do
        Append(~ranks, <Dimension(A), Level(A), LRatio(A, 1)>);
    end for;
    printf "JRANK N=%o factors=%o\n", N, ranks;
end for;
printf "ALQ_DONE\n";
quit;
