from single import bounds
from fractions import Fraction as F
from itertools import combinations
def bound():
 bounds()
 r=F('.04')*F('.209')
 delta=F('.011')
 a=1-F('.8')*delta;b=1+delta
 z=F('.2')*delta
 assert a==F('.9912')
 # Diagonal sum and absolute sum of all off-diagonal neutral (mod-five fixed) shifts.
 assert F('.04')*6*F('1.208')-6*r*delta>F('.289')
 assert F('.04')*6*F('1.209')+6*r*delta<F('.291')
 assert F('.04')*6*F('1.209')+2*r*delta<F('.291')
 p=[F('.996')]+[F('1.996')]*3
 q=[F('1.004')]+[F('2.004')]*3
 # Error from at least one non-nearest transverse realization in a two-hop term.
 # Union bound by marking either exceptional step. For each of the other two slots
 # the non-transverse row absolute sum is at most q+.0001.
 defect=sum(2*z*b*(q[i]+F('.0001'))*(q[j]+F('.0001')) for i,j in combinations(range(4),2))
 # When both steps are nearest, either both remaining factors are diagonal or both
 # are off-diagonal. The latter are conservatively bounded in either sign.
 L=sum(a*a*(p[i]-F('.291'))*(p[j]-F('.291'))-b*b*F('.291')**2 for i,j in combinations(range(4),2))-3*b*b-defect
 U=sum(b*b*((q[i]-F('.289'))*(q[j]-F('.289'))+F('.291')**2) for i,j in combinations(range(4),2))-3*a*a+defect
 lo=a**4-4*z*b**3;hi=b**4
 print('short path interval',float(L),float(U),'exceptional',float(defect),'four hop',float(lo),float(hi))
 e=F('.025')
 margin=(24*hi+2*e)*r*r
 Dlo=L-margin;Dhi=U+margin
 assert Dlo>Dhi-Dlo and Dlo>margin
 above=(2*lo-2*e)/Dhi
 below=(hi+2*e)/Dlo
 print('range',float(Dlo),float(Dhi),'target lower',float(above),'alternative upper',float(below))
 return above,below
if __name__=='__main__':bound()
if __name__=='__main__':
 high,low=bound()
 assert low<F('.15')<high
