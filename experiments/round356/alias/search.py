import math,cmath,model as m,sys
m.dim=3;n=32
from functools import lru_cache
def search(N,P,lo=50,hi=1800):
 step=math.tau/N
 th=[0]+[m.eig(k*step,n,1)[0] for k in range(1,N//2+1)]
 def gap(k,q):return P*(th[min(k,N-k)]+th[min(k+q,N-k-q)]+th[q]-math.tau)
 out=[]
 for q in range(lo,hi):
    selection=[]
    # 3 peaks 1,3,5 and their reflected partners cover distinct spatial pairs.
    for j in range(3):
        center=N*(2*j+1)//10
        for s in (-1,1):
            a=center-q//2
            b=a+s*N//15
            if gap(a,q)<0 or abs(b+q)>N//2 or b<0 or gap(b,q)>0:continue
            for i in range(20):
                c=(a+b)//2
                if c in (a,b):break
                if gap(c,q)>0:a=c
                else:b=c
            k=min([a,b],key=lambda k:abs(gap(k,q)))
            selection.append([k,gap(k,q)])
    selection.sort(key=lambda a:abs(a[1]))
    out.append([len([1 for _,x in selection if abs(x)<1.5]),q,selection])
 return sorted(out,key=lambda z:(-z[0],sum(abs(x) for _,x in z[2])))
if __name__=='__main__':
 for N in [61440,122880,245760]:
    print(N)
    z=search(N,16384,round(N*.004),round(N*.022))
    for a in z[:4]:print(a)
