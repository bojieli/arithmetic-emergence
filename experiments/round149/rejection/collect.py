import os,sys
from pathlib import Path
from math import pi
from concurrent.futures import ThreadPoolExecutor
import tempfile,subprocess as sp,json
here=Path.cwd()
exec(Path('../../round147/spectrum/waves.py').read_text().split('jobs=[')[0])
s=s.replace('return real(psi[ii(i,mod(w-B))]*polar(1.,phi+(kind-3)*t));','if(kind==6)return real(psi[ii(i,mod(w-B))]*polar(1.,phi+t+tau*(w-B)/L));return real(psi[ii(i,mod(w-B))]*polar(1.,phi+(kind-3)*t));')
s=s[:s.index(' auto read=')]+''' auto read=[&](int n){
   cout<<setprecision(17)<<n*dt;
   for(int j=-36;j<=36;j++){
    Z z{};
    for(int i=0;i<125;i++)z+=u[B+j][i]*conj(psi[ii(i,mod(j))])*(10/norm2);
    cout<<" "<<real(z)<<" "<<imag(z);
   }
   cout<<endl;
 };
 nt=1176;
'''+s[s.index(' for(int n=0;n<=nt;n++){'):]
s=s.replace('if(n%(d/2)==0)read(n);','if(n==0||n==nt)read(n);')
(here/'projection.cpp').write_text(s)
def job(key):
 a,b,g,k,p=key
 args=(8,1,a,b,1,1,g,120,.15,1,19.5,k,p)
 r=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,args)],text=True).splitlines()]
 assert len(r)==2 and all(len(x)==147 for x in r)
 print(key,r[-1][:3],flush=True)
 return key,r
jobs=[(2,b,.001,4,p)for b in range(5)for p in [0,pi/3]]+[(2,2,g,4,p)for g in [0,.032]for p in [0,pi/3]]+[(a,b,.001,4,p)for a,b in [(2,-1),(-1,2),(-1,-1)]for p in [0,pi/3]]
jobs+=[(2,2,g,k,.733)for g in [0,.001,.032]for k in [0,4,6]]+[(2,2,.001,k,pi/3)for k in (1,2,3,5)]
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/sim'
 sp.run(['c++','-O3','-std=c++17','-x','c++','-','-o',exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(5)as pool:
  with (here/'local.jsonl').open('w') as out:
   for row in pool.map(job,jobs):out.write(json.dumps(row)+'\n');out.flush()
