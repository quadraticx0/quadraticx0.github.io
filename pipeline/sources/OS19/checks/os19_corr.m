// Corrected coordinates for the printed points of Ozman-Siksek (arXiv:1806.08192v3) whose printed
// coordinates do not lie on the (printed = recomputed) model. Found by diag_points.m (logs/diag_*.log):
// the K-points of the model in the fibre of the j-map above the printed j-invariant.
// Printed j-invariants are kept, so that check_corr.m re-tests them.
procedure SetPoint(~A, N, name, cf)
    L := A[N];
    for i in [1..#L] do
        if L[i][1] eq name then
            L[i] := <L[i][1], L[i][2], cf, L[i][4], L[i][5], 0>;
        end if;
    end for;
    A[N] := L;
end procedure;
// X_0(38): printed coordinates are not on the model (no permutation / sign of theta helps)
SetPoint(~OSPoints, 38, "P_1", func< t | [ 0, (-t-1)/2, -1, 1 ] >);        // j = 0 (base point of num/den)
SetPoint(~OSPoints, 38, "P_2", func< t | [ 0, 0, (-t-1)/2, 1 ] >);         // j = 54000
SetPoint(~OSPoints, 38, "P_3", func< t | [ 0, -t/2, (-t-2)/2, 1 ] >);      // j = 8000
// X_0(51) P_2: printed first coordinate (-t+1)/9 should be (-t+5)/9
SetPoint(~OSPoints, 51, "P_2", func< t | [ (-t+5)/9, (2*t-1)/9, (2*t-1)/9, (t+4)/9, 1 ] >);
// X_0(81) P_1: printed (-t/2, (t-1)/2, t/2, ,1) should be (-t/2, (t-2)/2, t/2, 1)
SetPoint(~OSPoints, 81, "P_1", func< t | [ -t/2, (t-2)/2, t/2, 1 ] >);
// X_0(75) P_1: printed 4th coordinate (t-3)/2 should be (-t-3)/2 (diag_places.m: the only degree 2 place
// with j in {j0, conj(j0)} is the conjugate of this point)
SetPoint(~OSPoints, 75, "P_1", func< t | [ (-3*t+1)/2, (t-3)/2, (-3*t-1)/2, (-t-3)/2, 1 ] >);
