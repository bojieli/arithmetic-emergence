from math import comb
from multiprocessing import Pool
from collections import defaultdict
from itertools import product
import csv

def mul(a,b,N,d):
 out=defaultdict(int)
 for (u,x),v in a.items():
    for (w,y),z in b.items():
        if u+w<=d:
            out[u+w,(x+y)%N]+=v*z
 return out

def jet(N,k,d,omega,b=1):
 # q(t=i tau), derivative indexed by tau order, unscaled A powers
 K=N//2
 q=[{(0,0):1},{}]
 for j,v in {1:1,k:b}.items():
    for a in [j,-j]:
        q[0][1,a%N]=v
        q[1][1,a%N]=omega[j]*v*(1 if a>0 else -1)
 C=[]
 J={}
 for t in range(d+3):
    # Collect exact derivatives of M(q^2)/2 and q*M(q^2)/2.
    acc=defaultdict(int)
    for l in range(t+1):
        weight=comb(t,l)
        for key,v in mul(q[l],q[t-l],N,d).items():acc[key]+=v*weight
    C.append({(u,j):v*(omega[min(j,N-j)]**2//2) for (u,j),v in acc.items() if j and v})
    acc=defaultdict(int)
    for l in range(t+1):
        weight=comb(t,l)
        for key,v in mul(q[l],C[t-l],N,d).items():acc[key]+=v*weight
    q.append(dict(acc))
    if t%2:continue
    # 2J = sum_signed j q_{-j} q'_j
    charge=defaultdict(int)
    for l in range(t+1):
        weight=comb(t,l)
        for (u,j),v in q[l].items():
            if j==0:continue
            scalar=(N-j if j>K else -j)*v*weight
            for w in range(1,d-u+1):
                charge[u+w]+=scalar*q[t-l+1].get((w,N-j),0)
    if t==0:
        assert charge[2]==sum(2*m*omega[m]*v*v for m,v in {1:1,k:b}.items())
    else:
        for u,v in charge.items():
            if v and u not in J:J[u]=t,v
 return J

def expect(N,k):
 K=N//2
 L=K//k+1
 d=2*L-int(N%k==0 or K%k==0)
 if d%2:return d,d-1
 raw=(d*k-N) in (k-1,k+1)
 return d,d-2 if L%2 or raw else d

def task(job):
 N,k,mode=job
 K=N//2
 w={'flat':[0]+[2]*K,
    'scrambled':[0]+[2]+[2*(1+(j*17+5*N)%9) for j in range(2,K+1)],
    'extreme':[0]+[2]+[2 if j==k else 2**(j+4) for j in range(2,K+1)]}[mode]
 d,time=expect(N,k)
 J=jet(N,k,d,w,3 if k>1 and mode=='scrambled' else 1)
 return N,k,mode,d,time,min(J,default=-1),*J.get(d,(-1,0))
if __name__=='__main__':
 jobs=[(N,k,m) for N in range(3,26,2) for k in range(1,N//2+1) for m in ['flat','scrambled','extreme']]
 with open('check.csv','w') as f,Pool(3) as pool:
    out=csv.writer(f)
    out.writerow('N k spectrum predicted_degree predicted_time first_degree time derivative'.split())
    for row in pool.imap(task,jobs):
        out.writerow(row);f.flush()
        if row[3:5]!=row[5:7] or row[-1]>=0:print(row)
