// CM discriminant of each j-invariant in a list.
// Run from pipeline/magma with:  magma -b Groups:=../work/cm_groups.txt cm_check.m
// Input lines "d a b": j = a + b*sqrt(d) in Q(sqrt(d)).  Output lines "CM d a b D" (D = 0: no CM).
SetColumns(0);
for l in [ l : l in Split(Read(Groups), "\n") | #l gt 0 ] do
    s := Split(l, " ");
    d := StringToInteger(s[1]); a := Rationals()!eval s[2]; b := Rationals()!eval s[3];
    if b eq 0 then
        jinv := Rationals()!a;
    else
        K<r> := QuadraticField(d); jinv := K!a + b*r;
    end if;
    tf, D := HasComplexMultiplication(EllipticCurveWithjInvariant(jinv));
    printf "CM %o %o %o %o\n", d, a, b, tf select D else 0;
end for;
printf "CM_DONE\n";
quit;
