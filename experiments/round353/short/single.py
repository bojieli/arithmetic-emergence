from itertools import combinations
from fractions import Fraction as F
def bounds():
 scale=F('.04');gamma=F('.032');K=F('.209')
 high=F('2.004')
 M=list(map(F,['.1','.11','.33','.79']))
 S=list(map(F,['.02','.022','.066','.17']))
 for i in range(3):
  R=scale*(gamma*(6*6*(1+K)+16*6*K)*M[i]**2+M[i]**5)
  for q in [M,S]:
   z=(high-(i==0))*q[i]+(q[i-1] if i else 0)+R
   print(i+1,float(z),float(q[i+1]))
   assert z<=q[i+1]
 delta=F('.011');assert 2*gamma*max(S)<delta
 a=1-delta;b=1+delta
 r=scale*K
 Z=F('.132');Q=F('.097');u=F('.0001')
 assert scale*(6*K+2+6*K*delta)<Z
 assert 2*scale*(1+K+K*delta)<Q
 assert F('.8')*r*delta<u
 f=[F('.996')]+3*[F('1.996')]
 g=[F('1.004')]+3*[F('2.004')]
 L=sum(a*a*(f[i]-Z)*(f[j]-Z)-b*b*Q*(g[i]+g[j]+Q) for i,j in combinations(range(4),2))-3*b*b
 U=sum(b*b*(g[i]+u)*(g[j]+u) for i,j in combinations(range(4),2))-3*a*a
 print('path coefficients',float(L),float(U),float(a**4),float(b**4))
 assert L>F('9.7') and U<F('15.6')
 # At most 24 extra four-hop paths. Each has weight at most b^4.
 e=F('.025')
 margin=(24*b**4+2*e)*r*r
 assert margin<F('.002')
 Dlo=F('9.7')-margin;Dhi=F('15.6')+margin
 assert Dlo>Dhi-Dlo and Dlo>margin
 above=(2*a**4-2*e)/Dhi
 below=(b**4+2*e)/Dlo
 print('orientation margin',float(Dlo),float(Dhi-Dlo),'target lower',float(above),'alternative upper',float(below))
 assert below<F('.115')<above
if __name__=='__main__':bounds()
