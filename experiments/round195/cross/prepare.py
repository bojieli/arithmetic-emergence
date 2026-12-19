from predict import *
K=.20890894205034952
r=1+.04*(.2*math.log(84.79318771573914)-.8)
g=[1,r,r,1]
def free(m,W,nt=1600):
 step=.025
 lam=2*(1-math.cos(delta))
 phase=[cmath.exp(1j*m*delta*x)for x in range(5)]
 def lap(v):
  return [4*v[5*x+y]-v[5*((x+1)%5)+y]-v[5*((x-1)%5)+y]-phase[x]*v[5*x+(y+1)%5]-phase[x].conjugate()*v[5*x+(y-1)%5] for x in range(5)for y in range(5)]
 A=[1.]+[0.]*24;B=[int(i%5==0)for i in range(25)]
 P=[v*W[1]for v in A];Q=[v*W[3]for v in B];A=[v*W[0]for v in A];B=[v*W[2]for v in B]
 trace=[]
 for n in range(nt+1):
  trace.append([A[::5],B[:5]])
  gn=g[n%4];h=gn*g[(n+1)%4];dt=step*(1 if n else .5)*K*gn**2
  a=lap(A);l=lap(B)
  P=[p-dt*z for p,z in zip(P,a)];Q=[p-dt*(z+lam*b0)for p,z,b0 in zip(Q,l,B)]
  A=[x+step*p/h for x,p in zip(A,P)];B=[x+step*p/h for x,p in zip(B,Q)]
 return trace
def describe(v):
 p=sum(abs(x)**2 for x in v)
 return [sum(abs(x)**4 for x in v)/p**2]+[sum((x.conjugate()*v[(j+k)%5]).real for j,x in enumerate(v))/p for k in (1,2)]
if __name__=='__main__':
 W=json.load(open('launch.json'))[1]
 z=[a+b for a,b in zip(free(1,W[:4]),free(2,W[4:]))]
 features=[sum(map(describe,row),[]) for row in z]
 gap,nearest=min((math.dist(v,features[797]),i)for i,v in enumerate(features)if i!=797)
 base=[sum(abs(x)**2 for x in v)*.01 for v in z[797]]
 sol=json.load(open('filter.json'))['row100']
 print('gap,nearest,tolerance',gap,nearest,.45*gap)
 print('nominal power',base)
 print('R189 filter l1',sol['l1'])
 Path('config.json').write_text(json.dumps(dict(target=features[797],tol=.45*gap,power=base,w=sol['w'])))
