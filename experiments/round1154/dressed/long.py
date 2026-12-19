from pathlib import Path
import subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
Path('longdata').mkdir(exist_ok=True)
def go(job):
 u,w,b,d=job
 raw=subprocess.check_output(['./long',str(u),str(d),'1','.05','1',str(w),'0',str(b),'1'])
 j,s,c=np.frombuffer(raw).reshape(-1,3).T
 assert len(j)==160001
 q=j+s
 norm=abs(j[0])+abs(s[0])
 x=(q-q[0])/norm;y=x+(c-c[0])/norm
 short=max(abs(x[:2001]))
 if w==70 and b==0:
  ref=np.loadtxt('../../round1151/charge/checked/70_'+str(u)+'_1_0.05_0')
  assert max(abs(ref[:,1]-x[::20]))<1e-10
 np.savez_compressed('longdata/'+'_'.join(map(str,job)),raw=x[::20],corrected=y[::20])
 return (*job,short,max(abs(y[:2001])),max(abs(x)),max(abs(y)),max(abs(x))/max(abs(y)),np.mean(x[120000:]),np.mean(y[120000:]))
jobs=[(u,w,b,d) for w in [70,80] for b,d in [(.1,1),(0,1),(1,8)] for u in [0,1]]
with ThreadPoolExecutor(3) as pool:
 for r in pool.map(go,jobs):print(*r,flush=True)
