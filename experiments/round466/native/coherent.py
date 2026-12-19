from launch import *
from radial import M
U=np.linalg.eigh(M(1))[1]
raw=Path('direct.cpp').read_text()
src='''
   int ii=lround(100/h);
   for(int j=0;j<B;j++)printf(" %.14g %.14g",v[ii*B+j],derivative(ii*B+j,ii));
   printf("\\n");
'''
raw=raw[:raw.index('     double e=0;')]+src+raw[raw.index('    }\n    for(int i=1;i<last;i++){\n     double D=damp'):]
Path('coherent.cpp').write_text(raw)
subprocess.run('g++ -O3 -march=native -ffast-math coherent.cpp -o coherent',shell=True,check=True)
def run(w):
    name=f'coh{w}'
    init(np.load(f'dipfine_{w}_4.npz'),.5,200,name+'.bin')
    y=np.loadtxt(subprocess.check_output(['./coherent','.5','.025','0',name+'.bin','400','6000']).splitlines(),skiprows=1)
    n=len(y);Z=y.reshape(n,5,5,2)
    sig=(U.T@np.einsum('nxzi,z->nxi',Z,np.exp(2j*np.pi*np.arange(5)/5)/5))
    np.savez_compressed(name+'.npz',t=np.arange(n)*.4,sig=sig)
    print(w,len(y),flush=True)
with ThreadPoolExecutor(5) as p:list(p.map(run,[.387,.3878,.388,.3882,.3894]))
