from layer import *
import ctypes as ct
lib=ct.CDLL('./solver.dylib')
buf=np.ctypeslib.ndpointer(dtype='float64',flags='C_CONTIGUOUS')
lib.solve.argtypes=[ct.c_int,buf,buf,ct.c_double]
def generate(n,m,seed):
    # Uniform grid offset, iid signed axes orient bond midpoints
    rng=np.random.default_rng([921,n,m,seed])
    k=n//m
    s=rng.choice([-1,1],size=(k**3,3))
    start=rng.integers(250,size=k**3)
    sign=rng.integers(2,size=(k**3,3))
    delta=rng.permuted(np.broadcast_to(np.arange(3),(k**3,3)),axis=1)
    phases=rng.integers(250,size=(k**3,3))
    r=rng.integers(125,size=k**3)
    X=np.indices((n,n,n))[::-1]
    origin=rng.uniform(0,m,3)
    ind=[];raw=[];seams=[]
    for i in range(3):
        pos=X-np.reshape(origin,(3,1,1,1));pos[i]+=.5
        cube=np.floor(pos/m).astype(int)%k
        a=cube[0]+k*cube[1]+k*k*cube[2]
        # use centered local lattice coords to preserve periodicity
        local=np.floor(pos%m).astype(int)
        # floor(pos%m) vs X_j: shifted by a constant per axis and direction. Undo floor offsets.
        local[i]-=int(np.floor(-origin[i]+.5)-np.floor(-origin[i]))
        v=(local*s[a].transpose(3,0,1,2)).sum(0)-(s[a,i]<0)+start[a]
        raw.append(v);ind.append(a)
        seams.append(np.roll(a,-1,axis=2-i)!=a)
    raw=np.array(raw);ind=np.array(ind);seams=np.array(seams)
    for name,sh in [('shared',delta*0),('step',sign),('split',delta),('iid',phases),('right',delta)]:
        p=q[(raw+sh[ind,np.arange(3)[:,None,None,None]])%250]
        if name=='right':p=moves[p,r[ind]]
        valid=np.array([(idx[:,x]==np.roll(x,-1,axis=2-i)).any(0)for i,x in enumerate(p)])
        assert (valid|seams).all()
        yield name,p,1-valid.mean()
def solve(p,g):
    out=np.zeros(11)
    it=lib.solve(p.shape[1],np.ascontiguousarray(T[p,g]),out,1e-8)
    assert 0<it<2000 and out[9]<1e-8
    return out[:9].reshape(3,3)
if __name__=='__main__':
 print('n patch seed method defect first second gap_aniso1 gap_aniso2')
 for n,m,num in [(16,2,32),(16,4,32),(24,6,24),(32,8,16),(32,16,16)]:
    for seed in range(num):
        for name,p,f in generate(n,m,seed):
            d=[solve(p,g)for g in [34,84]]
            print(n,m,seed,name,f,*[x.trace()/3 for x in d],*[np.ptp(np.sqrt(np.linalg.eigvalsh(x)))for x in d],flush=True)
