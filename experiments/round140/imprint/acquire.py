from pathlib import Path
import os,subprocess as sp,sys,json,tempfile
from concurrent.futures import ThreadPoolExecutor
out=Path.cwd()
os.chdir('../../round139/transport')
sys.path.insert(0,'.')
from focus import focused
s=focused().replace('Z A{},B1{},V{};', 'Z A{},B1{},V{},I{};double total=0;').replace('V+=hk*U[i];','V+=hk*U[i];I+=hk*norm(R[i]);total+=h*norm(R[i]);')
s=s.replace('return min(abs(A)', '''Z r=I*A*conj(B1);
   cout<<" "<<abs(I)/total<<" "<<arg(r*r)<<" "<<total*dt<<" "<<min(abs(A),abs(B1))*.005/d;
   return min(abs(A)''')
s=s.replace('for(int i:{loc,imax,L/2})for(int r:{1,2,4})cout<<" "<<obs(i,r);','for(int r:{1,2,4}){int k=obs(loc,r);cout<<" "<<k;}')
def job(j):
 r=[list(map(float,x.split()))for x in sp.check_output([exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==341 and all(len(x)==25 for x in r)
 return j,r
jobs=[(8,1,a,b,1,1,g,120,.15,1)for g in [.001,.25,0]for a,b in [(2,b)for b in range(-1,5)]+[(-1,2),(-1,-1)]]
with tempfile.TemporaryDirectory()as t:
 exe=t+'/imp'
 sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(3)as p:results=list(p.map(job,jobs))
(out/'data.json').write_text(json.dumps(results))
