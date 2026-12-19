from theory import *
from pathlib import Path
import json,math,subprocess,tempfile,concurrent.futures
src=Path('../infrared/direct.cpp').read_text().replace('t<=24576','t<=atoi(argv[4])').replace('t%4096==0','t==atoi(argv[4])')
cases=[(3680,p) for p in [100,-100,30,-30,10,-10,3,-3,0]]+[(6000,100),(6000,-100),(3660,3),(3660,-3)]
with tempfile.TemporaryDirectory() as d:
 exe=d+'/test'
 Path(exe+'.cpp').write_text(src)
 subprocess.run(['c++','-std=c++17','-O3',exe+'.cpp','-o',exe],check=True)
 def calc(case):
  n,p=case
  t=8*round(8/(rate*(abs(p) or 3)*1e-6))
  x=y=peak=1.
  l=spatial(n)
  u=v=A*(1+p*1e-6)
  for _ in range(t):
   g=.2*math.log(abs(u))
   x,y=2*x-y+h*h*x*(g-.8-l),x
   u,v=2*u-v+h*h*u*(g-16),u
   peak=max(peak,abs(x))
  z=float(subprocess.check_output([exe,str(n),str(p),'1e-6',str(t)],text=True).split()[1])
  print(n,p,t,peak,z,z/peak-1,flush=True)
  return dict(N=n,ppm=p,ticks=t,linear=peak,observed=z,error=z/peak-1)
 with concurrent.futures.ThreadPoolExecutor(5) as pool:rows=list(pool.map(calc,cases))
Path('nonlinear.json').write_text(json.dumps(rows,indent=1))
