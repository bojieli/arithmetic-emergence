import math,json
from pathlib import Path
from math import sin,cos,sqrt,asin,pi
K=.208908942050349870787
eta=1.00352172165
# Use the checker ratio calculated from the exact scalar cell equations.
r=.415245429464073140856
eta=r+.04*(12*(1+K)+.2)
a0,b0=1+eta,1+1/eta
G=2/(1+eta)
D0=(a0+b0-2)*(a0+b0)/8
def terms(a,b):
 return G*(a*b*b-a-b)+(2-G)*(a*a*b-a-b)
R0=terms(a0,b0)/(8*D0)
gamma=.001
M=[.21591825714206947,.2887050573598009]
def mode(l):
 u=.04*l
 a,b=a0-u,b0-u
 d=u*(a0+b0-2-u)
 theta=2*asin(sqrt(d*(a+b+a*b))/2)
 rate=(a*b*(a+b)-2*(a+b))*.04/(.8*sin(theta))
 ratio=.08*l*terms(a,b)/(theta*sin(theta))
 return theta/.8,rate,ratio
def evaluate(e,m,k,branch,t):
 q0=2*pi*k/5
 c=sqrt(D0*(1+K-.96*K*e*e))
 A=1+K-K*e**2
 def state(p):
  q=.2*e*p
  l=e**2*(m+4*K*sin(.5*(q0+q))**2)+4*A*sin(2.5*q)**2
  w,u,z=mode(l)
  v=u*.2*(2*K*e*e*sin(q0+q)+10*A*sin(5*q))
  return w/e,v,-gamma*z*w/e,l
 def root(a,b,target,rise=True):
  for i in range(54):
   mid=(a+b)*.5
   if (state(mid)[1]<target)==rise:a=mid
   else:b=mid
  return (a+b)*.5
 p0=root(-.4/e,.4/e,0)
 a,b=p0,3.5/e
 for i in range(57):
  x,y=(2*a+b)/3,(a+2*b)/3
  if state(x)[1]<state(y)[1]:a=x
  else:b=y
 peak=(a+b)/2
 z=dict(e=e,m=m,k=k,branch=branch,t=t,c=c,maximum=state(peak)[1]/c,center=p0)
 if z['maximum']<t:return z
 p=root(p0,peak,t*c) if branch=='low' else root(peak,3.5/e,t*c,False)
 H,v,B,l=state(p);assert abs(v-t*c)<1e-8
 def deriv(j,h):
  return (state(p-2*h)[j]-8*state(p-h)[j]+8*state(p+h)[j]-state(p+2*h)[j])/(12*h)
 def acc(h):return (-deriv(1,h)*B+v*deriv(2,h))/(gamma*R0*c*c)
 u=H-v*(p-p0)
 a=acc(.00025)
 z.update(p=p,H=H,w0=state(p0)[0],l=l,v=v,B=B,clock=-B/(gamma*R0*H),dilation=u/(state(p0)[0]*sqrt(1-t*t)),lapse=-B*(1-t*t)/(gamma*R0*u),unfolded=(H-v*(p+q0/(.2*e)))/(state(p0)[0]*sqrt(1-t*t)),acc=a,target=1-2*t*t,err=abs(a-1+2*t*t),numerr=abs(a-acc(.0005)))
 return z
if __name__=='__main__':
 print(eta,D0,R0,sqrt(D0*(1+K)))
 rows=[evaluate(.5**i,m,k,b,t) for i in range(8) for m in M for k in (0,1) for b in ('low','high') for t in [0.,.125,.25,.5,.68,.8,.9,.95]]
 for i in range(8):
  for k in (0,1):
   a=[d for d in rows if d['e']==.5**i and d['k']==k and d['branch']=='low' and 'acc' in d]
   print(i,k,len(a),*[round(d['acc'],8) for d in a if d['t']==.68],*[format(max(abs(d[j]-1)for d in a),'.3g')for j in ('dilation','lapse')],format(max(d['err'] for d in a),'.4g'),sum(max(abs(d['dilation']-1),abs(d['lapse']-1),d['err'])<.01 for d in a))
 print(max(d.get('numerr',0) for d in rows))
 Path('results.json').write_text(json.dumps(rows,indent=1))
