from pathlib import Path
import subprocess,json,tempfile,math
from statistics import mean
def rms(s):return math.sqrt(mean(x*x for x in s))
if Path('1.bin').exists() and Path('3.bin').exists():
 with tempfile.TemporaryDirectory() as d:
  exe=d+'/probe'
  subprocess.run(['c++','-std=c++17','-O3','force.cpp','-o',exe],check=True)
  lines=subprocess.check_output([exe],text=True).splitlines()
 Path('integrals.txt').write_text('\n'.join(lines)+'\n')
else:
 lines=Path('integrals.txt').read_text().splitlines()
raw={}
for line in lines:
 l=line.split();raw[tuple(map(float,l[:6]))]=float(l[-1])
out=[]
for k in (0,1):
 for h in [.5,1,2]:
  for lev in range(4):
   values=[]
   for seed in range(1,5):
    rows=[[raw[lev,seed,s,k,h,r] for s in (1,-1,0)] for r in (8,12,16,20,24)]
    sn=rms(x-(1-k) for x,y,z in rows)
    pair=rms((x-y)/2-(1-k) for x,y,z in rows)
    noise=rms(z for x,y,z in rows)
    values.append([sn,pair,noise])
    out.append(dict(k=k,width=h,level=lev,seed=seed,forces=rows,single=sn,paired=pair,noise=noise))
   print(k,h,lev,*['%.5g'%max(g) for g in zip(*values)])
Path('results.json').write_text(json.dumps(out,indent=1))
