from score import *
for key in ['Q0.005_1','Q0.01_1','Q0.005_0','P0.01','P0.0']:
 _,r=load(key)
 c=[x[-2]for x in r[500:2001]]
 w=peak(c,.033);A=abs(spec(c,w))
 u=[x[19]for x in r[600:2101]]
 print(key,A,abs(spec(u,w*2))/A**2,abs(spec(u,w*3))/A**3)
 for D,i in zip([100,200,400,800],[3,12,21,30]):
  for t in [1600,3200]:
   q=(r[-1][i+4]-r[t//2][i+4])/(4800-t)
   m=(r[-1][i+3]-r[t//2][i+3])/(4800-t)
   print(D,t,*['%.7g'%x for x in [m,q,m/q,m/A**6,q/A**6]])
