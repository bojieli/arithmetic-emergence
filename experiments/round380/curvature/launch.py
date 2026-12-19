from pathlib import Path
import sys,json,subprocess as sp
r=int(sys.argv[1])
src=Path('vary.cu').read_text()
src=src.replace('int main(int argc',Path('sample.cu').read_text()+'\nint main(int argc')
src=src.replace(' int limit=argc',' T *cross=alloc<T>(2430); T host[2430]; FILE*raw=fopen("sample.tmp","wb");\n int limit=argc')
src=src.replace('   int side=4*R', '''   sampleCross<<<10,128>>>(q,p,pp,cross,N,center,k==0);
   CK(cudaMemcpy(host,cross,sizeof(host),cudaMemcpyDeviceToHost));
   assert(fwrite(host,sizeof(host),1,raw)==1);
   int side=4*R''')
assert src.count('sampleCross')==2 and 'T *cross' in src
Path('cross.cu').write_text(src)
sp.run(['/usr/local/cuda/bin/nvcc','-arch=native','-O3','cross.cu','-o','cross'],check=True)
for a in [12,10]:
 for s in ['0_0','31_3']:
    name=f't{r}_{a}_250_{s}'
    args=json.loads(Path(name+'.json').read_text())['args']
    print(name,flush=True)
    with open(name+'.replay','w') as out:sp.run(['./cross',*map(str,args)],stdout=out,check=True,timeout=480)
    assert Path('sample.tmp').stat().st_size==421*2430*4
    Path('sample.tmp').rename(name+'.bin')
