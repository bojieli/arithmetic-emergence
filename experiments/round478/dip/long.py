from launch import *
from radial import M
raw=Path('direct.cpp').read_text().replace('lround(.4/dt)','lround(1/dt)').replace('C*h*Q);','C*h*Q);')
raw=raw.replace('fflush(stdout);','''for(int j=0;j<B;j++)printf(" %.12g %.12g",v[cut*B+j],derivative(cut*B+j,cut));
   printf("\\n");fflush(stdout);''').replace('%.14g\\n",e','%.14g",e')
Path('long.cpp').write_text(raw)
subprocess.run('g++ -O3 -march=native -ffast-math long.cpp -o long',shell=True,check=True)
def run(job):
    w,edge,noise=job
    name=f'L{w}_{edge}_{noise}'
    file='../r466/dipfine_0.3894_4.npz' if w==.3894 else 's4f_0.38798_4.npz'
    init(np.load(file),1,200,name+'.bin')
    if noise:
        q=np.fromfile(name+'.bin')
        X=q[2:].reshape(2,1002,5,5)
        e=np.linalg.eigh(M(1))[1][:,3]
        X[0]+=1e-4*np.exp(-np.arange(1002)[:,None,None]**2/200)*e[None,:,None]*np.cos(2*np.pi*np.arange(5)/5)
        q.tofile(name+'.bin')
    with open(name+'.txt','w') as f:subprocess.run(['./long','1','.025','0',name+'.bin',str(edge),'40000'],stdout=f,check=True)
    y=np.loadtxt(name+'.txt',skiprows=1)
    Z=y[:,11:].reshape(len(y),5,5,2)
    sig=np.einsum('nxzi,z->nxi',Z,np.exp(2j*np.pi*np.arange(5)/5)/5)
    np.savez_compressed(name+'.npz',a=y[:,:11],sig=sig)
    print(name,flush=True)
with ThreadPoolExecutor(6) as p:list(p.map(run,[(w,e,n) for w in [.3894,.38798] for e,n in [(400,0),(800,0),(400,1)]]))
