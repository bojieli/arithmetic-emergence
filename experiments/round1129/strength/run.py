import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
def go(c):
 g,s,a=c
 n=f'data/{g}_{a}_{s}'
 with open(n+'.bin','wb') as u,open(n+'.energy','wb') as e:
  subprocess.run(['./'+g,'1','0','70','.009208151015845567','1','.05',str(a),str(s)],stdout=u,stderr=e,check=True)
 print(n,flush=True)
Path('data').mkdir(exist_ok=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(go,[(g,s,a) for a in [.0005,-.0005,.00025,-.00025] for g in ['f','m'] for s in [200,600]]))
