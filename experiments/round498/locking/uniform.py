from event import *
import numpy as np
def trial(n,p,x,v,rng):
    rows=[list(w.items())for w in graph(n,p)]
    ref=plain(rows,x,v)
    A=np.zeros((N,N),complex)
    for i,row in enumerate(rows):
        for j,w in row:A[i,j]=w
    I=np.eye(N)
    # Four-step transfer matrix trace. Entries are commuting polynomials of A.
    u=I;a=np.zeros_like(A)
    for c in coefs:
        u=A@u
        a+=c*u
    D=[(g*I-.04*a)for g in core.G]
    tr=D[3]@D[2]@D[1]@D[0]-D[3]@D[2]-D[3]@D[0]-D[1]@D[0]-D[2]@D[1]+2*I
    # Incoming queue for site i from j consists of up to two values.
    # Presence of all incoming messages guarantees space at every output, including self.
    from collections import deque
    init=np.asarray([v,x]+ref[:6]).T
    class Uniform:
        def __init__(self,i,q):
            self.row=tr[i,:]
            self.history=deque(init[i])
            self.read=q[i]
            self.write=[u[i] for u in q]
        def fire(self):
            if not all(self.read):return None
            data=np.fromiter((queue.popleft()for queue in self.read),dtype=complex,count=N)
            nextvalue=np.sum(self.row*data)-self.history.popleft()
            self.history.append(nextvalue)
            for queue in self.write:
                assert len(queue)<2
                queue.append(self.history[4])
            return nextvalue
    q=[[deque([init[j,4]]) for j in range(N)] for _ in range(N)]
    actors=[Uniform(i,q)for i in range(N)]
    count=[0]*N
    order=list(range(N))
    err=0.
    for sweep in range(200):
        rng.shuffle(order)
        for i in order:
            y=actors[i].fire()
            if y is None:continue
            j=count[i]+6
            if j<T:err=max(err,abs(y-ref[j][i]))
            count[i]+=1
        if min(count)>=T-6:break
    print('uniform',n,p,min(count),max(count),err,flush=True)
    assert min(count)>=T-6 and err<1e-9
rng=random.Random(349)
field=lambda:[complex(rng.uniform(-1,1),rng.uniform(-1,1))for _ in range(N)]
x,v=field(),field()
for n in (1,4):
    for p in (points[0],points[1],points[3]):trial(n,p,x,v,rng)
