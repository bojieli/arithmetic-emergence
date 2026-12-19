from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess as sp,tempfile,json
def source():
 s=Path('../../round134/encounter/encounter.cpp').read_text()
 s=s[:s.index(' auto read=')]+Path('read.inc').read_text()+s[s.index(' for(int n=0;n<=nt;'): ]
 return s.replace('argc==10&&(n==0||n==12*d||n==24*d||n==32*d||n==nt)','n%(d/2)==0')
def job(j):
 v=sp.check_output([exe,*map(str,j)],text=True)
 r=[list(map(float,t.split()))for t in v.splitlines()]
 assert len(r)==81 and all(len(t)==19 for t in r)
 return j,r
if __name__=='__main__':
 jobs=[(8,1,a,b,1,1,g,40,.15)for a in range(-1,5)for b in range(-1,5)for g in [.001,0]]
 jobs+=[(d,1,2,b,s,1,.001,40,.15)for d,s in [(8,-1),(8,0),(16,1)]for b in range(5)]
 with tempfile.TemporaryDirectory()as td:
  exe=td+'/test'
  sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=source(),text=True,check=True)
  with ThreadPoolExecutor(4)as pool:results=list(pool.map(job,jobs))
 Path('records.json').write_text(json.dumps(results))
