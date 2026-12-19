from pathlib import Path
import subprocess,sys,numpy as np
d=np.load('media.npz');a=d['media'].reshape(-1,125,125)
laws=['native','cyclic','linear','random']
def graph(s,i):
 if s in (0,2):return d['ids']
 if s==1:return (np.arange(125)[:,None]+np.array([-7,-1,1,7]))%125
 rng=np.random.default_rng(109400+i)
 while True:
    pairs=[]
    for _ in range(2):
        p=rng.permutation(125)
        for k in [-1,1]:pairs.append(np.roll(p,k)[np.argsort(p)])
    g=np.stack(pairs,1)
    if np.all(np.diff(np.sort(g),axis=1)>0):return g
def run(lane):
 for s in range(4):
    for i in range(lane,48,4):
        rng=np.random.default_rng(1094000+i)
        off=int(rng.integers(125))
        g=graph(s,i)
        f=Path(f'raw/{s}_{i}.npz')
        if f.exists():continue
        data=g.astype('i').tobytes()+a[i].T.astype('d').tobytes()
        u=subprocess.check_output(['./observer',str(int(s==2)),str(109400+i),str(off)],input=data)
        x=np.frombuffer(u,'d').reshape(10,5,32,3,125).transpose(0,2,1,3,4).reshape(320,5,3,125)
        assert np.isfinite(x).all() and np.max(abs(x))<4
        p=rng.permutation(125)
        np.savez(f,x=x[:,:,:,p],target=np.argsort(p)[g[p]],speed=np.sqrt(a[i,off,p]))
        print(s,i,off,np.std(x),flush=True)
if __name__=='__main__':run(int(sys.argv[1]))
