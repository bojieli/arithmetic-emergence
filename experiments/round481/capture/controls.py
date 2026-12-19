from pathlib import Path
import subprocess
src=Path('capture.cpp').read_text().replace('if(mode){','if(mode==1){').replace('    int k=o+j;','''    int k=o+j;''').replace('   for(int j=0;j<B;j++){\n    int k=o+j;', '''   if(mode==2){
      double m=0;for(int j=0;j<B;j++)m+=g[j]/B;
      for(int j=0;j<B;j++)g[j]-=m;
   }
   if(mode==3){
      V[i]=0;
      for(int j=0;j<B;j++){
         g[j]=.172745751406263*x[j];
         V[i]+=.5*x[j]*g[j];
      }
   }
   for(int j=0;j<B;j++){
    int k=o+j;''')
assert 'if(mode==2)' in src
Path('controls.cpp').write_text(src)
subprocess.run('g++ -O3 -march=native -ffast-math controls.cpp -o controls',shell=True,check=True)
s=Path('run.py').read_text().split("if __name__")[0].replace("if name[0] in 'gio'","mode={'f100':2,'l100':3}.get(name,0)\n    if name[0] in 'fls'").replace("chirp={'i':-2,'o':2,'g':0}[name[0]]","chirp=0").replace('q=A.real;p=m*A.imag','q=A.real;p=m*A.imag\n        if name[0]=="s":p*=0').replace("'./capture',str(h),str(dt),'0'","'./controls',str(h),str(dt),str(mode)")
exec(s)
with ThreadPoolExecutor(3) as pool:list(pool.map(run,[(n,1,.05,600,600,.08,12000) for n in ['l100','f100','s100']]))
