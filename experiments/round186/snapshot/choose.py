from predict import *
import itertools
def solutions(M):
 x,y=[[a-b for a,b in zip(M[0],v)]for v in M[1:]]
 a,b,c,d=x;e,f,g,h=y
 p=c*h-g*d;q=a*h+c*f-e*d-g*b;r=a*f-e*b
 if q*q-4*p*r<=0 or abs(p)<1e-22:return
 for sign in [1,-1]:
  t=(-q+sign*math.sqrt(q*q-4*p*r))/(2*p)
  u=-(a+c*t)/(b+d*t)
  A,B=[(1/math.hypot(1,l),l/math.hypot(1,l))for l in (t,u)]
  weights=[a*b for a in A for b in B]
  gains=[sum(a*b for a,b in zip(w,z))for w,z in [(weights,v)for v in M]]
  if min(gains)*max(gains)<=0 or max(gains)-min(gains)>1e-9*abs(gains[0]):continue
  yield A,B,gains[0]
def choose(N=640):
 T=[[[predict(m,b,N,i=i,j=j)for i,j in itertools.product(range(2),repeat=2)]for b in range(3)]for m in (1,2)]
 def matrix(t,k):return [[v[t]for v in traces]for traces in T[k]]
 candidates=[]
 for t in range(40,N-5):
  opts=[list(solutions(matrix(t,k))) for k in (0,1)]
  for pair in itertools.product(*opts):
   gain=min(abs(x[-1])for x in pair)
   slopes=[]
   for k,(A,B,h)in enumerate(pair):
    for step in [-1,1]:
     for row in matrix(t+step,k):
      slopes.append(abs(sum(x*y*z for (x,y),z in zip(itertools.product(A,B),row))/h-1))
   candidates.append((gain/(.02+max(slopes)),t+1,gain,max(slopes),pair))
 return sorted(candidates,reverse=True)
if __name__=='__main__':
 x=choose()
 print(len(x))
 for r in x[:3]:print(r)
 print('strong',max(x,key=lambda r:r[2]))
