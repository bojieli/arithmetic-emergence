import math,subprocess
from concurrent.futures import ThreadPoolExecutor
def go(job):
 n,t,e=job
 p=n//2-.25
 def f(d):
  r=subprocess.check_output(['./small',str(n),'0',str((.009208151015845567/d)**(p-1)),str(d),str(t),'0'],text=True).split()
  assert float(r[6])<1e-11
  return float(r[5])
 d=2**e
 return n,t,e,math.log(f(d//4)/f(d),4),2*p-1
with ThreadPoolExecutor(4) as pool:
 for row in pool.map(go,[(n,t,e) for n in [9,11] for t in [.05,.025] for e in [14,24,36,48,60]]):print(*row)
