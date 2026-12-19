import math
from model import *
from pathlib import Path
import json,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
params=[]; rows=[]
for m in (4,8,16,32,64,128,256):
 d,modes=parameters(m)
 params.append(d)
 if m>64:continue
 g=d['rate']*3e-6
 for n,l,z,phase in modes:
  for p in (-3,3):
   for key,b in [('scaled',round(8/g)),('fixed',round(2327120*params[0]['h']/d['time']))]:
    k=cmath.sqrt(g*g-(phase-d['target'])**2)
    pred=math.asinh(abs(g*cmath.sinh(k*b)/k))
    rows.append(dict(m=m,n=n,p=p,mode=key,ticks=2*m*b,pred=pred,request=[m,d['A'],d['h'],p,l,z.real,z.imag,2*m*b]))
  if m==4:break
with tempfile.TemporaryDirectory() as t:
 exe=t+'/e'
 subprocess.run(['c++','-O3','-std=c++17','evolution.cpp','-o',exe],check=True)
 def get(r):
  v=subprocess.check_output([exe],text=True,input=' '.join(map(str,r['request']))+'\n')
  a,b,c,d=map(float,v.split())
  r.update(peak=a,loggain=b,widepeak=c,widelog=d)
  return r
 with ThreadPoolExecutor(5) as pool:rows=list(pool.map(get,rows))
for r in rows:
 if r['mode']=='scaled' or r['n']==3680:print(r['m'],r['n'],r['p'],r['mode'],*[round(r[k],5) for k in ['pred','loggain','peak','widepeak']])
Path('results.json').write_text(json.dumps(dict(params=params,rows=rows),indent=1))
