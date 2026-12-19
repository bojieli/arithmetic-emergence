import sys
sys.path.insert(0,'../../round828/store')
from score import *
import cell as C
P=C.indices(C.G)
words=np.arange(4096)
offsets=np.zeros((4096,7),int)
for j in range(6):
 offsets[:,j+1]=idx[(words>>(2*j))&3,offsets[:,j]]
for seed in [4,7]:
 path=np.frombuffer(bytes.fromhex(ref[seed]),'u1')
 proposals=[]
 for j in range(N):
    off=P[offsets[:,1:],path[j]]
    ii=np.where((off[:,5]==path[(j+6)%N])&np.any(off!=path[(j+np.arange(1,7))%N],axis=1))[0]
    for i in ii:proposals.append([j,i,*off[i,:5]])
 p=np.array(proposals)
 sites=(p[:,0,None]+np.arange(1,6))%N
 to=p[:,2:]
 b=T[path];s=np.ones_like(b)
 held=np.zeros(N)
 F0=1/np.mean(1/b,axis=0)
 found={}
 for step in range(1,257):
    f=b*s
    a=np.roll(f,1,0)-f
    c=np.roll(f,-1,0)-f
    ds=.22*(a+c)
    held+=(.22*(a*a+c*c)-b*ds*ds).mean(1)/N
    held=.5*held+.25*(np.roll(held,1)+np.roll(held,-1))
    s+=ds
    cost=(s*s@T.T-(s*s*b).sum(1)[:,None])/N**2
    worst=np.max(cost[sites,to]/held[sites],axis=1)
    for n in np.where(worst<=1)[0]:
        j,i=p[n,:2]
        d=(1/T[to[n]]-1/b[sites[n]]).sum(0)
        fnew=(s*b)[(j+np.arange(6))%N].mean(0)
        change=lambda y:-np.mean(y*y*d/(1+y*d/N))/N
        changed=tuple((int(u),int(v)) for u,v in zip(sites[n],to[n]) if path[u]!=v)
        found.setdefault(changed,[]).append((step,j,i,worst[n],change(fnew),change(F0)))
 print('seed',seed,'unique changes',len(found))
 for key,v in found.items():
    print(key,min(x[0] for x in v),max(x[0] for x in v),'windows',len(v),'directed opportunities',sum(x[4]<-1.e-13 for x in v),'best',*min(v,key=lambda x:x[3]))
