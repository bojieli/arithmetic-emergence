from itertools import product
import numpy as np
G=list(product(range(5),repeat=3));N=len(G)
I={g:i for i,g in enumerate(G)}
def mul(g,r):
 x,y,z=g;a,b,c=r
 return ((x+a)%5,(y+b)%5,(z+c+x*b)%5)
steps={'X':(1,0,0),'x':(4,0,0),'Y':(0,1,0),'y':(0,4,0)}
word='XXXXYXXXXYXXXXYXXYxxxyxYY'
def seq(word):
 q=G[0];a=[]
 for h in word:
    a.append(q);q=mul(steps[h],q)
 return a,q
def euler():
 left={i:list(steps) for i in G};s=[G[0]];path=[]
 while s:
    g=s[-1]
    if not left[g]:path.append(s.pop())
    else:s.append(mul(steps[left[g].pop()],g))
 return path[::-1][:-1]
def indices(path):
 return np.array([[I[mul(p,g)] for g in G] for p in path])
def rlabel(q):
 return np.array([I[mul(p,q)]for p in G])
a,q=seq(word*5)
assert len(set(a))==N and q==G[0]
H=indices(a)
B=indices(euler())
M=sum(np.eye(N)-np.eye(N)[rlabel(h)] for h in steps.values())/8
# R719 speed multiset, 25 per speed, randomly permuted once
rng=np.random.default_rng(718)
speeds=np.array([.45,.65,.9,1.1,1.45])
b=rng.permutation(np.repeat(speeds,25))**2
def cell(p):
 u=b[p];v=np.roll(u,-1,axis=0)
 ux=(u/(u+v)).mean(axis=0)
 k=(u*v/(u+v)).mean(axis=0)
 t=1/(1/(u+v)).mean(axis=0)
 return np.column_stack([k+t*ux**2,k+t*(1-ux)**2,-k+t*ux*(1-ux)])
def directional(c,x,y):
 return c@np.array([x*x,y*y,2*x*y])
if __name__=='__main__':
 print('word',word,seq(word)[1])
 print('mass',np.unique(np.linalg.eigvalsh(M).round(7),return_counts=True))
 print('micro',np.sqrt(b).min(),np.sqrt(b).max(),'shared speed',1/np.sqrt((1/b).mean()))
 for tag,p in [('X',indices(seq('X'*5)[0])),('XY',indices(seq('XY'*5)[0])),('tour',H),('Euler',B)]:
    bh=1/(1/b[p]).mean(axis=0)
    print(tag,len(p),'speed range',np.sqrt(bh.min()),np.sqrt(bh.max()),'distinct',len(np.unique(bh.round(9))))
    print('matrix effect k=.8',np.max(abs(np.linalg.eigvalsh(M+.64*np.diag(bh))-np.linalg.eigvalsh(M)-.64/(1/b).mean())))
    if tag in ('tour','Euler'):
        print('equal histogram error',np.max(abs(np.sort(b[p],axis=0)-np.sort(b[p],axis=0)[:,:1])))
        print('pair counts',len(set((x,y) for x,y in zip(p[:,0],np.roll(p[:,0],-1)))))
        c=cell(p)
        print('entries',c.min(axis=0),c.max(axis=0))
        for x,y in [(1,0),(0,1),(np.sqrt(.5),np.sqrt(.5)),(np.sqrt(.5),-np.sqrt(.5))]:
            d=directional(c,x,y);print('direction',x,y,'range',np.sqrt(d.min()),np.sqrt(d.max()),'indices',d.argmin(),d.argmax())
if __name__=='__main__':
 # Pure parallel-transport gradient. Constant X and Y changes along axes
 for dim in [1,2]:
    links=indices([steps[s] for s in 'XY'[:dim]])
    # exact 5-periodic spectrum in both spatial axes, via microscopic Fourier angles
    e=[]
    for j in product(range(5),repeat=dim):
        L=sum(2*np.eye(N)-np.exp(2j*np.pi*u/5)*np.eye(N)[p]-np.exp(-2j*np.pi*u/5)*np.eye(N)[p].T for u,p in zip(j,links))
        e.extend(np.linalg.eigvalsh(L))
    print('transport',dim,'null count',sum(np.abs(e)<1e-8),'gap',min(u for u in e if u>1e-8))
