from settings import *
def bend(row):
 return slope(row[-11:])-slope(row[:11])
def integrate(row):
 return list(accumulate([.8*(x+y) for x,y in zip(row,row[1:])],initial=0))
def forecast(c,ref):
 def response(j):return 100*bend(integrate(integrate([v[j] for v in ref])))
 beta,dx=metrics(c['r'],c['q'])
 return dict(T=response(5),Tc=response(6),beta=beta,Dx=dx,polar=beta*dx)
def predict(f,cal):
 out={}
 for key in ('T','Tc'):
  m=cal['B']*f[key]/cal[key]
  d=m*f['polar']/cal['polar']
  out[key]=dict(metric=m,dispersion=d,absolute=f[key]*f['polar'])
 return out
