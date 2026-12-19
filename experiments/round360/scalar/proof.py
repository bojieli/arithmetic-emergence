from fractions import Fraction as F
from itertools import combinations
from hidden import check
def prove():
 check()
 # Bound nonlinear residual in each neutral slice, following bounds.md.
 def R(m):return F('.04')*(F('.032')*(36*F('1.209')+96*F('.209'))*m*m+m**5)
 m=list(map(F,['.1','.11','.33']))
 A=F('2.004');p=F('.705');q=F('.715')
 B=F('1.705');C=F('1.715');P=F('.291')
 ct=max(abs(p*B**2-q-C),abs(q*C**2-p-B))
 c1=2*q*C+C*C-2
 assert 2*p*B+B**2>2
 S=F('.02')*(ct+c1*P+(q+2*C)*P**2+P**3)+(A*A+1)*R(m[0])+A*R(m[1])+R(m[2])
 print('tick 3 mean',float(S));assert S<F('.06')
 r=F('.04')*F('.209');delta=F('.004')
 assert 2*F('.032')*F('.066') < F('.0043')
 # tick 2 refine by a nested estimate
 S2=F('.02')*(q*C-1+(q+C)*P+P**2)+A*R(m[0])+R(m[1])
 assert p*B>1 and S2<F('.06') and 2*F('.032')*F('.06')<delta
 # D bounds incl off-diagonal pair. Each nontransverse off diagonal
 # step has abs row sum <.291 and the next has to return that displacement.
 # <=2 steps per displ., each <.049. Both have same type and sign except W±4.
 u=1+delta;a=1-F('.8')*delta;e=F('.2')*delta
 l=a**4-4*e*u**3;h=u**4
 assert F('.04')*F('1.209')<F('.049')
 D=F('0');E=D
 for i,j in combinations(range(4),2):
  cost=2*e*u*(A-(i==0)+F('.0001'))*(A+F('.0001'))
  D+=a**2*(B-(i==0))*B-u**2*P*2*e*r-cost
  E+=u**2*((C-(i==0))*C+P*2*F('.049'))+cost
 D-=3*u**2;E-=3*a**2
 D-=(24*h+F('.05'))*r*r;E+=(24*h+F('.05'))*r*r
 print('D',float(D),float(E),'four',float(l),float(h))
 # A single dominant label implies normalized entries one 1 and four 0
 # each disturbed by .001 or less. Compare centered sums directly.
 z=F('.002')
 assert (24*h+F('.025'))*r*r/D < z/2
 assert 30*((F('.8')-z)**3-4*(F('.2')+z)**3)**2>((F('.8')+z)**2+4*(F('.2')+z)**2)**3
 # Signed centered sums within each group, in units rho^4.
 # Absolute centered residuals bounded by 4.2 each, broad remainder bound.
 assert 4*h+F('.05') < F('4.2')
 V=5*F('4.2')**2;T=5*F('4.2')**3
 eps=r*r/D;x=F(5,6)*V*eps**2
 Y=F('7.5')*V+F(25,6)*T*eps
 rem=(F(25,3)*T*eps+(3+x)*(F(5,6)*V)**2*eps**2+Y*Y*eps**2)/(F('12.5')*D*D)+V/D**2*((1+x)**3-1)
 print('remainder',float(rem))
 # group variance bounds. pairwise-square sums divided by group size.
 err=F('.05')
 v22lo=F(2,3)*(2*l-err)**2-err**2/2
 v22hi=(2*(2*h+err)**2+(2*(h-l)+err)**2)/3
 v13=((l-err)**2+(3*l-err)**2+(3*l-h-err)**2)/3-err**2/2
 v12=((h+err)**2+(2*h+err)**2+(2*h-l+err)**2)/3-(l-err)**2/2
 v11=(2*(h+err)**2+(h-l+err)**2)/3
 v111=(h-l+err)**2
 v112=((h-l+err)**2+2*(2*h-l+err)**2)/3
 lo=v22lo/E**2-rem;hi=v22hi/D**2+rem
 under=max(v12,v11,v111,v112)/D**2+rem;over=v13/E**2-rem
 print('target',float(lo),float(hi),'alternative',float(under),float(over))
 assert under<F('.023')<lo<hi<F('.04')<over
 gap=min(F('.023')-under,lo-F('.023'),F('.04')-hi,over-F('.04'))
 print('minimum margin',float(gap),'Q noise coefficient',float(gap*F('12.5')))
if __name__=='__main__':prove()
