from stencil import *
from precision import gap
def add(*p):return [sum(v[i]for v in p if i<len(v))for i in range(5)]
def scale(v,t):return [c*t for c in v]
def prod(x,y):return [sum(x[i]*y[j-i]for i in range(j+1))for j in range(5)]
def axial():
 a,b=ab(0);l,d,f=higher(0)
 T=[0,1,-1/12,1/360,-1/20160];s=[0,1,-1/3,2/45,-1/315]
 L=scale(prod(T,add([1],scale(s,a),scale(prod(T,s),l))),B)
 u=scale(L,1/25)
 P=prod(u,add([Q0],scale(u,Q1),scale(prod(u,u),Q2),scale(prod(prod(u,u),u),-1)))
 theta2=add(P,scale(prod(P,P),1/12),scale(prod(prod(P,P),P),1/90),scale(prod(prod(P,P),prod(P,P)),1/560))
 G=[x/(.64*lattice.c**(2*i))for i,x in enumerate(theta2)]
 j=next(j for j in (2,3,4)if abs(G[j])>1e-12)
 k=G[j]*(1-.6**(2*j-1)-.4**(2*j-1))
 print('omega2',*['%.13g'%x for x in G])
 print('critical_angle_power',j-1,'D_coefficient',k,'limit_ratio',.0096/(.0096-k))
 print('n scaled_axial_gap scaled_angular_gap denominator_ratio_cont_to_lattice')
 for n in [4,8,16,32,64,128,512,2048]:
  x=gap(n,variant)*n**(2*j-2)
  y=gap(n,variant,j-1)*n**(2*j-2)
  print(n,'%.13g %.13g %.13g'%(x,y,-.0096/y))
 assert abs(x-k)<1e-7
if __name__=='__main__':axial()
