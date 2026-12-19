import math
from response import C,lam,angle
def gradients(case,p,grad,i):
 def v(q):
  def omega(x):return angle(C-case['base']-lam(x))/.8
  e=.0002
  return .2*(omega(q+e)-omega(q-e))/(2*e)
 assert len(grad)==1809
 T=[math.atan2(b,a) for a,b,c,d,n in grad]
 H=[math.atan2(d,c)/5 for a,b,c,d,n in grad]
 V=list(map(v,T))
 assert abs(T[0]-case['q'])<1e-10 and abs(H[0]-case['q'])<1e-10
 def interval(a,b):
  l=V[a:b+1]
  if i==2 and b==904:l[-1]=l[-2]
  u=math.fsum((x+y)/2 for x,y in zip(l,l[1:]))/(b-a)
  observed=(p[b]-p[a])/(1.6*(b-a))
  return dict(start=a*8,end=b*8,predicted=u,observed=observed,
   fixed_error=abs(case['speed']-observed),gradient_error=abs(u-observed),
   initial_q=T[a],final_q=T[b],final_q5=H[b],disagreement=max(abs(x-y) for x,y in zip(T[a:b+1],H[a:b+1])))
 l=[interval(j,j+452) for j in range(0,1808,452)]
 return dict(quarters=l,halved=all(x['gradient_error']<.5*x['fixed_error'] for x in l[2:]))
