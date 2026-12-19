from theory import *
def best(n):
 qstar=.2/n/math.sqrt(3)
 out=[]
 for N in range(32000,160000,320):
    step=2*m.pi/N
    i=round(qstar/step);q=i*step
    if abs(q/qstar-1)>.005:continue
    a,b=q,.12
    for _ in range(15):
        k=.5*(a+b)
        if sum(m.eig(p,n,1)[0] for p in [q,q,m.pi-k,m.pi+k-2*q])>2*m.pi:a=k
        else:b=k
    j=round((m.pi-k)/step)
    delta=sum(m.eig(p,n,1)[0] for p in [q,q,step*j,step*(-2*i-j)])-2*m.pi
    out.append((abs(delta),N,j,i,q/qstar))
 return sorted(out)
if __name__=='__main__':
 for n in (32,40,48,56,60):print(n,best(n)[:2])
