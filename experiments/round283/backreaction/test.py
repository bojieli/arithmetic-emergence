from dynamics import *
def taps(r,n,l=3):
 target=features(r,0,1/n,(0,0,0))[0]+3.90*(1+K-K/n**2)
 P=[at(r,n,delta*x/l,delta*y/l,target)for x,y in box(1,1,l)]
 for p,q in zip(P,P[1:]+P[:1]):yield create(r,n,p,q)
def measure(info,d,g,N):
 expected=inner(rev(info[1][4]),info[0][4])/dot(d,d)
 x=[run(info,d,j*pi/2,g,N)for j in range(4)]
 def estimate(i):return complex(x[1][i]-x[3][i],x[2][i]-x[0][i])/2
 z=estimate(0)
 return dict(q=cmath.phase(z),raw=cmath.phase(estimate(4)),intensity=cmath.phase(estimate(5)),theory=cmath.phase(expected),amp=abs(z),magnitude=abs(estimate(5)),error=abs(z/(expected*g*g)-1)if g else abs(z),C=max(t[1]for t in x),T=max(t[2]for t in x),charge=max(t[3]for t in x))
def panel(r,n,g,N=32):
 z=[measure(t,d,g,N)for t,d in taps(r,n)]
 expected=tau*pow(r,-1,5)/5
 row={k:abs(prod(exp(1j*t[k])for t in z)-exp(1j*expected))for k in ['q','raw','intensity','theory']}
 return dict(r=r,n=n,g=g,**row,edges=z)
if __name__=='__main__':
 rows=[panel(r,n,g)for g in [.004,.002,.001,.0005,0.]for r in (1,-1,2,-2)for n in (1,4)]
 Path('results.json').write_text(json.dumps(rows,indent=1))
 for g in [.004,.002,.001,.0005,0.]:
  z=[x for x in rows if x['g']==g]
  t=[y for x in z for y in x['edges']]
  print(g,[max(x[k]for x in z)for k in ['q','raw','intensity','theory']],min(x['amp']for x in t))
  print([max(x[k]for x in t)for k in ['error','C','T','charge','amp']])
