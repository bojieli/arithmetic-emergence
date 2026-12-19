from pathlib import Path
import json,subprocess as sp,numpy as np,sys
r=int(sys.argv[1])
src=Path('vary.cu').read_text().replace('int main(int argc',Path('slice.cu').read_text()+'\nint main(int argc')
src=src.replace(' int limit=argc',' T *out=alloc<T>(4000000); vector<T> host(4000000);\n int limit=argc')
src=src.replace('   int side=4*R','''   if(k>=lround(80/dt)&&k%lround(40/dt)==0){
     assert(abs(center)<N/2-51);
     snapshot<<<7813,128>>>(q,p,pp,out,N,int(round(center)),atoi(argv[15]));
     CK(cudaMemcpy(host.data(),out,host.size()*sizeof(T),cudaMemcpyDeviceToHost));
     FILE*file=fopen(("snap"+to_string(int(round(k*dt)))+".tmp").c_str(),"wb");
     assert(fwrite(host.data(),sizeof(T),host.size(),file)==host.size());fclose(file);
   }
   int side=4*R''')
Path('bands.cu').write_text(src)
sp.run(['/usr/local/cuda/bin/nvcc','-arch=native','-O3','bands.cu','-o','bands'],check=True)
for amp in (10,12):
 for suffix in ('0_0','31_3'):
    n=f't{r}_{amp}_250_{suffix}'
    args=json.loads(Path(n+'.json').read_text())['args']
    args[3]=160
    print(n,flush=True)
    with open(n+'.replay','w') as o:sp.run(['./bands',*map(str,args),str(r)],stdout=o,check=True,timeout=400)
    assert np.array_equal(np.loadtxt(n+'.replay'),np.loadtxt(n+'.dat')[:161])
    for t in [80,120,160]:Path(f'snap{t}.tmp').rename(Path(n+f'_{t}.raw'))
    print(n,'verified',flush=True)
