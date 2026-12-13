// Count all quadratic closed points above the specified CM (K,j).
// For h=1 this implementation requires K to be the CM field.
// For h=2 it requires K=Q(j). Both conditions are checked.
// Run from pipeline/magma with LevelN:=... and Groups:=... as in fibres.m.
SetColumns(0); SetNthreads(1);
N:=StringToInteger(LevelN);
printf "GENUS %o %o\n",N,Dimension(CuspForms(N));
print "METHOD CM orbits";
lines:={}; rep:=AssociativeArray();
scalars:=[s:s in [1..N]|GCD(s,N) eq 1];
for i,j in [0..N-1] do
 v:=<i,j>;
 if GCD([i,j,N]) eq 1 and not IsDefined(rep,v) then
  Include(~lines,v);
  for s in scalars do rep[<i*s mod N,j*s mod N>]:=v; end for;
 end if;
end for;
assert #lines eq N*&*[1+1/p:p in PrimeDivisors(N)];
function number(D,h)
 t:=D mod 2; u:=(t^2-D) div 4;
 function mult(v,w)
  i,j:=Explode(v); a,b:=Explode(w);
  return rep[<(i*a-u*j*b) mod N,(i*b+j*a+t*j*b) mod N>];
 end function;
 C:=[v:v in lines|GCD(v[1]^2+t*v[1]*v[2]+u*v[2]^2,N) eq 1];
 seen:={}; count:=0;
 for v in lines do
  if v in seen then continue; end if;
  U:={v};
  if D in {-3,-4} then
   w:=mult(v,<0,1>); Include(~U,w); Include(~U,mult(w,<0,1>));
  end if;
  seen join:=U;
  // A line class fixed by the Cartan modulo global units.
  if exists{a:a in C|mult(v,a) notin U} then continue; end if;
  i,j:=Explode(v); fixed:=rep[<(i+t*j) mod N,-j mod N>] in U;
  if (h eq 1 and not fixed) or (h eq 2 and fixed) then count+:=1; end if;
 end for;
 if h eq 1 then assert IsEven(count); count:=count div 2; end if;
 return count;
end function;
for line in Split(Read(Groups),"\n") do
 if #line eq 0 then continue; end if;
 s:=Split(line," "); d:=StringToInteger(s[1]); K<w>:=QuadraticField(d);
 a:=Rationals()!eval s[2]; b:=Rationals()!eval s[3];
 ok,D:=HasComplexMultiplication(EllipticCurveFromjInvariant(a+b*w)); assert ok;
 f:=HilbertClassPolynomial(D); assert Evaluate(f,a+b*w) eq 0;
 h:=Degree(f);
 if h eq 1 then assert b eq 0 and D lt 0 and d lt 0 and IsSquare(D*d);
 else assert h eq 2 and b ne 0; end if;
 n:=number(D,h);
 printf "CM_ORDER %o %o %o\n",D,h,n;
 printf "ISOLATED %o %o %o %o %o 0\n",N,d,a,b,n;
end for;
print "DONE",N;
quit;
