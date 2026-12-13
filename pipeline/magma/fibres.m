// Exact fibre counts for the finite levels. Use only with a nonhyperelliptic
// canonical curve. The section-space dimension tests check the chosen pencil.
// The input has one line d a b for each j = a+b*sqrt(d), following verify.py.
SetNthreads(1);
SetColumns(0); SetSeed(712);
N:=StringToInteger(LevelN);
C:=CuspForms(N); g:=Dimension(C);
r:=2*g-2; mu:=Integers()!(N*&*[1+1/p:p in PrimeDivisors(N)]);
m:=Floor(mu/r)+3; prec:=m*r+mu+1;
assert g ge 3;
printf "GENUS %o %o\n", N,g;
print "N genus degree m q-bound",N,g,mu,m,prec;
Z:=Integers(); F:=GF(1009);
R<q>:=PowerSeriesRing(Z,prec+2);
S:=[R![Z!Coefficient(a,j):j in [1..prec]]+O(q^prec) where a:=qExpansion(b,prec+2):b in Basis(C)];
function mat(L,d,F)
 return Matrix(F,[[Coefficient(b,i):i in [0..d-1]]:b in L]);
end function;
function piv(A)
 return [Minimum(Support(v)):v in Rows(EchelonForm(Transpose(A)))|v ne 0];
end function;
// Basis over the pencil A,B with primitive degrees 0,1,2,3.
found:=false;
for attempt in [1..20] do
 if N in [118,141] or assigned DensePencil then
  A:=&+[Random([-1,0,1])*s:s in S]; B:=&+[Random([-1,0,1])*s:s in S];
 else
  A:=attempt eq 1 select S[1] else S[1]+Random(S);
  B:=attempt eq 1 select S[2] else Random(S)+Random(S);
 end if;
 I:=piv(mat([A,B] cat S,r+1,F));
 if #I ne g then continue; end if;
 S1:=[A,B] cat [S[i-2]:i in I|i gt 2];
 L:=[A*b:b in S1] cat [B*b:b in S1[2..g]];
 L cat:=[S1[i]*S1[j]:i,j in [3..g]|i le j];
 I2:=piv(mat(L,2*r+1,F));
 if #I2 ne 3*g-3 or I2[2*g-1] ne 2*g-1 then continue; end if;
 S2:=[L[i]:i in I2|i ge 2*g];
 L3:=[A^3,A^2*B,A*B^2,B^3] cat [A^(2-j)*B^j*b:b in S1[3..g],j in [0..2]] cat [A*b:b in S2] cat [B*b:b in S2];
 if Rank(mat(L3,3*r+1,F)) ne 5*g-6 then continue; end if;
 P:=mat(L3,3*r+1,F);
 if not exists(b){b:b in [s*u:s in S1[3..g],u in S2]|Rank(VerticalJoin(P,mat([b],3*r+1,F))) eq 5*g-5} then continue; end if;
 T:=[R!1] cat S1[3..g] cat S2 cat [b];
 wt:=[0] cat [1:i in [3..g]] cat [2:i in [3..g]] cat [3];
 U:=&cat[[T[i]*A^(m-wt[i]-k)*B^k:k in [0..m-wt[i]]]:i in [1..r]];
 h:=#U; assert h eq (2*m-1)*(g-1);
 if Rank(mat(U,m*r+1,F)) ne h then continue; end if;
 print "trial",attempt; found:=true; break;
end for;
assert found;
assert Rank(mat(U,m*r+1,F)) eq h;
print "basis",h,Cputime();
// Compute all pairs (G,F) of sections satisfying jG=F.
e:=R!([1] cat [240*(&+[v^3:v in Divisors(i)]):i in [1..prec-1]]);
e6:=R!([1] cat [-504*(&+[v^5:v in Divisors(i)]):i in [1..prec-1]]);
e3:=e^3; delta:=R![Coefficient(e3-e6^2,j) div 1728:j in [0..prec-1]];
W:=mat([a*e3:a in U] cat [-a*delta:a in U],prec,Z);
print "kernel",Cputime(),e+O(q^4),delta+O(q^4);
time K:=Kernel(ChangeRing(W,Rationals()));
print "relations",Dimension(K),h-mu,Cputime();
assert Dimension(K) eq h-mu;
T0:=Matrix(Basis(K)); M0:=ChangeRing(LCM([Denominator(a):a in Eltseq(T0)])*T0,Z); time H:=LLL(Saturation(M0):Proof:=false);
// LLL only shortens the basis. Check the full space exactly afterwards.
assert Nrows(H) eq h-mu and Rank(H) eq h-mu and IsZero(H*W);
R1<x>:=PolynomialRing(Z);
function poly(V)
 return Matrix([[R1![V[i,j+k]:k in [0..m-wt[b]]] where j:=1+(b eq 1 select 0 else &+[m+1-wt[u]:u in [1..b-1]]):b in [1..r]]:i in [1..Nrows(V)]]);
end function;
U1:=poly(ColumnSubmatrix(H,1,h)); U2:=poly(ColumnSubmatrix(H,h+1,h));

// Newton interpolation for a polynomial determinant of degree at most h.
function idet(M,h)
 xx:=BaseRing(M).1;
 values:=[Determinant(Evaluate(M,Z!n)):n in [0..h]];
 H:=Parent(xx)!0;
 base:=Parent(xx)!1;
 for k in [0..h] do
  assert IsDivisibleBy(values[1],Factorial(k));
  H+:=(values[1] div Factorial(k))*base;
  values:=[values[i+1]-values[i]:i in [1..#values-1]];
  base*:=(xx-k);
 end for;
 return H;
end function;
for line in Split(Read(Groups),"\n") do
 if #line eq 0 then continue; end if;
 s:=Split(line," "); d:=StringToInteger(s[1]); K<t>:=QuadraticField(d);
 a:=Rationals()!eval s[2]; b:=Rationals()!eval s[3];
 israt:=b eq 0;
 e:=LCM(Denominator(a),Denominator(b));
 M0:=e*U2-(Z!(a*e))*U1;
 M1:=-(Z!(b*e))*U1;
 // For quadratic j use restriction of scalars for the determinant only.
 M:=israt select M0 else BlockMatrix(2,2,[M0,M1,d*M1,M0]);
 nr:=Ncols(M);
 wi:=israt select wt else wt cat wt;
 inf:=Matrix([[Coefficient(u[i],m-wi[i]):i in [1..nr]]:u in Rows(M)]);
 assert Rank(ChangeRing(inf,F)) eq nr or Rank(inf) eq nr;
 I:=piv(ChangeRing(Evaluate(M,Z!131),F));
 if #I lt nr then I:=piv(ChangeRing(Evaluate(M,Z!131),Rationals())); end if;
 assert #I eq nr;
 time f:=idet(Matrix([M[i]:i in I]),(h-r)*(israt select 1 else 2));
 print a,Degree(f),Cputime();
 assert not IsZero(f);
 rt:=Roots(f,K);
 ct:=0; rat:=0;
 for v in rt do
  y:=v[1];
  J:=Evaluate(ChangeRing(M0,PolynomialRing(K)),y)+t*Evaluate(ChangeRing(M1,PolynomialRing(K)),y);
  // The full rank test removes extraneous roots of the chosen minor.
  if Rank(J) eq r then continue; end if;
  assert Rank(J) eq r-1;
  if israt and Eltseq(y)[2] eq 0 then rat+:=1; else ct+:=1; end if;
 end for;
 n:=israt select ct div 2 else ct;
 assert (not israt) or IsEven(ct);
 printf "FIBRE %o %o %o %o %o %o %o 0\n",N,d,a,b,ct,rat,n;
end for;
print "DONE",N;
quit;
