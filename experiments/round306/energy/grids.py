from theory import *
def search(n):
 qstar=.2/n/math.sqrt(3);out=[];high=m.pi-beta(n)
 for i in range(3,20):
    ideal=2*m.pi*i/qstar
    for N in range(5*math.ceil(ideal/1.005/5),int(ideal/.995)+1,5):
        if N>35000:continue
        step=2*m.pi/N;q=i*step
        def d(x):return 2*m.eig(q,n,1)[0]+m.eig(x,n,1)[0]+m.eig(-2*q-x,n,1)[0]-2*m.pi
        k=high
        for _ in range(3):k-=d(k)*2e-6/(d(k+1e-6)-d(k-1e-6))
        j=round(k/step)
        out.append((abs(d(j*step)),N,j,i,q/qstar))
 return sorted(out)
if __name__=='__main__':print([search(n)[:3] for n in (48,60)])
