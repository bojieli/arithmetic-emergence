from ground import *
s=Path('radial.cpp').read_text().replace('br,bi,mean','br,bi,mean,far, fai,fbr,fbi,dar,dai,dbr,dbi,dfar,dfai,dfbr,dfbi').replace(', fai',',fai')
s=s.replace('%.12g\\n",t','%.12g",t').replace('mu/25/h);','''mu/25/h);
 for(int mode=0;mode<3;mode++){
  int i=mode==1?1:lround(12/h);
  auto &Z=mode==0?u:p;
  for(auto w:{r0,i0,r1,i1}){
   double X=0;for(int j=0;j<25;j++)X+=Z[i*25+j]*w[j];
   printf(",%.12g",X/(25*i*h));
  }
 }
 puts("");''')
Path('branch.cpp').write_text(s)
subprocess.run('clang++ -O3 -std=c++17 -ffast-math -mcpu=native branch.cpp -o branch',shell=True,check=True)
import inspect
exec(inspect.getsource(execute).replace('./radial','./branch').replace("dest=f'","dest=f'branches/"))
Path('branches').mkdir(exist_ok=True)
cases=[(h,d,3072,k) for h,d in [(1,4),(1,8),(.5,4)] for k in ['ground','gauss']]
with ThreadPoolExecutor(5) as pool:
 for name in pool.map(execute,cases):print(name,flush=True)
