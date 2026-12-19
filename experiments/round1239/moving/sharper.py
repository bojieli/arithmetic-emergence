exec(open('preliminary.py').read().split('for v in')[0])
def local(t,s):
 j=f.sqrt(t*t-s*s)
 z=m*j
 amp=f.sqrt(2/(f.pi*z*(1-3/(4*z*z))))*(f.sqrt(1+(3/(4*z))**2)+3/(4*z))
 return m*m*R**3*amp*(t+s)/(3*c**3*j*j)
def hs(t,v,n):
 if v*t+L>=t:return 1
 def F(x):return 8*x**3-9*x**4+2*x**6
 # s=|y1-y2|/2R
 return f.sqrt(sum((F(i/n)-F((i-1)/n))*sum(local(t,f.sqrt((v*t)**2+(i*L/n)**2+2*v*t*i*L/n*(2*u/n-1)))**2/n for u in range(1,n+1)) for i in range(1,n+1)))
def alt(t,v,n):
 if v*t+L>=t:return 1
 def F(x):return 8*x**3-9*x**4+2*x**6
 return f.sqrt(sum((F(i/n)-F((i-1)/n))*sum(local(t,f.sqrt((v*t)**2+(i*L/n)**2+2*v*t*i*L/n*max(0,2*u/n-1)))**2/n for u in range(1,n+1)) for i in range(1,n+1)))
for v,T in [(.25,256),(.5,256),(.25,600),(.5,768),(.5,800),(.25,560)]:
 for fn in [hs,alt]:
  p,q=[fn(t,v,120) for t in (T/2,T)]
  r=(1+q/2+f.sqrt(q*q/4+2*p*p))/3
  print(v,T,fn.__name__,p,q,r,(1+q-2*p*p)/(3+q-4*p))
