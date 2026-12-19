import math,subprocess,tempfile,json
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
 exe=t+'/study'
 subprocess.run(['c++','-O3','-std=c++17','gaussian.cpp','-o',exe],check=True)
 lines=subprocess.check_output([exe],text=True).splitlines()
out=[]
for line in lines:
 d,N,R,mu,m,K,A,B,V,P,Q=map(float,line.split())
 a=A/P
 out.append(dict(d=int(d),N=int(N),R=int(R),mu=mu,m=int(m),K=K,K1=A,K2=B,V=V,V1=P,V2=Q,balance=a,curvature=(B-a*Q)/K))
for d in range(2,6):
 for mu in (0,.001):
  for N in (1200,4800,19200):
   z=[u for u in out if u['m']==24 and u['mu']==mu and u['N']==N and u['d']==d]
   print(d,mu,N,'V40',format(z[2]['V'],'.6g'),'curv',*[round(u['curvature'],6) for u in z])
print('refine',max(abs(a['curvature']-b['curvature']) for a,b in zip(out[::2],out[1::2])))
Path('results.json').write_text(json.dumps(out,indent=1))
