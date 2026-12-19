from settings import *
def integrate(row):return list(accumulate([.8*(x+y) for x,y in zip(row,row[1:])],initial=0))
def bend(x):
 n=(len(x)-1)//4+1
 return slope(x[-n:])-slope(x[:n])
def coefficients(r,q,c):
 high=c["mask"] & (1<<(r-1))
 partner=lambda z:C-z if high else z
 d=design(r,q)
 l=partner(d['base']+lam(q))
 chi=lapse.slope(l)
 def curvature(dp):
  return 2*(angle(partner(lapse.xy(r,dp)+lam(q)))-angle(partner(lapse.xy(r,0)+lam(q))))/(.8*dp*dp)
 dx=(4*curvature(.001)-curvature(.002))/3
 return dict(omega=angle(l)/.8,high=bool(high),q=q,chi=chi,Dx=dx)
def forecast(c,ref,r,key='wide'):
 g=.001
 co=coefficients(r,c['q'] if r==1 else c['q2'],c)
 nu=slope(phase(ref[key]))+(tau/1.6 if co['high'] else 0);v=c['target']
 I=integrate(ref['phi'])[-1]
 w=co['omega'];chi=co['chi'];ray=-co['Dx']*chi
 p=dict(gradient=-g*w*I,ray=chi*I,proper=-g*nu/(1-v*v)*I,filtered=-g*w*integrate(ref['filtered'])[-1],nominal=-g*w*integrate(ref['nominal'])[-1])
 def displacement(k):return integrate(integrate(ref[k]))
 a=displacement('gx');b=displacement('gx_cos');d=displacement('gx_nom')
 def models(f):return dict(gradient=g*f(a),ray=ray*f(a),cosine=g*f(b),cosine_ray=ray*f(b),nominal=g*f(d))
 return dict(**co,nu=nu,I=I,phase=p,bend=models(bend),x=models(lambda x:x[-1]),unit=bend(a),fields={k:ref[k] for k in ['phi','gx','gx_cos','gw','nominal','gx_nom','filtered']})
