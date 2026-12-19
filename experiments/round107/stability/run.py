from pathlib import Path
import json,math,subprocess,tempfile
from diagnostic import *
from certificate import certificate

def angular(r):
 k=15-10*math.cos(2*math.pi*r/5)
 def f(z):return z**5-10*z**3+k*z-4
 a,b=2.5,3
 assert f(a)<0 and f(b)>0
 for _ in range(60):
  t=(a+b)/2
  if f(t)>0:b=t
  else:a=t
 return float(K)*(4-t)
def bias_series():
 picks=[angular(1),angular(2)]+[float(K+(C/2-K)*D(i)/128) for i in range(129)]
 initials=[]
 for phi in biases:
  a,b,v,w,j=fit(phi)
  assert abs(a-At)<D('.1') and abs(b-Bt)<D('.1') and max(abs(v),abs(w))<D('.21')
  # correction formula C-D-F'0, D and C-3D-F'1
  da,db=derivatives(At,D(0))[0],derivatives(Bt,D(0))[0]
  u=C-25-da;q=C-75-db;z=1+da/25
  ca=At+D('.1')*(2*phi/(1+z))**2*(q/At-25*z*z/Bt)/(u*q-625)
  for k in range(3):
   initials.append(dict(phi=float(phi),kind=k,carrier=float([At,ca,a][k]),low=float(b),mean=float(v),lowmean=float(w)))
 inputs=str(len(picks))+'\n'+' '.join(map(str,picks))+'\n'
 for o in initials:inputs+=' '.join(str(o[k]) for k in ['kind','carrier','low','mean','lowmean'])+'\n'
 with tempfile.TemporaryDirectory() as tmp:
  exe=Path(tmp)/'series'
  subprocess.run(['c++','-std=c++17','-O3','series.cpp','-o',exe],check=True)
  lines=iter(subprocess.check_output([exe],input=inputs,text=True).splitlines())
 for o in initials:
  row=lambda:list(map(float,next(lines).split()))
  o['peak_mu'],o['peak_change'],o['zero_crossing'],o['last_mu']=row()
  o['neutral']=[row() for _ in range(10)]
  for g in ['original','modified']:
   data=[row() for _ in picks]
   assert all(math.isfinite(x) for r in data for x in r)
   o[g]=dict(first=data[:2],worst_short=max(data,key=lambda r:r[1]),worst_long=max(data,key=lambda r:r[2]),worst_end=max(data,key=lambda r:r[3]))
 assert next(lines,None) is None
 return initials
def main():
 proof=certificate();refs=[]
 for x in biases:
  o=fit(x)
  refs.append(dict(phi=float(x),orbit=list(map(float,o)),**band(o)))
 cases=bias_series()
 for k in range(3):
  subset=[o for o in cases if o['kind']==k]
  for g in ['original','modified']:
   for key,i in [('worst_short',1),('worst_long',2)]:
    r=max(subset,key=lambda o:o[g][key][i])
    print(k,g,key,r['phi'],r[g][key])
  print('max carrier change',max(o['peak_change'] for o in subset))
  for o in subset:
   if o['phi']>=0:print(k,o['phi'],o['zero_crossing'],o['peak_mu'],o['neutral'][5][1:3],o['neutral'][0][1:3])
 Path('results.json').write_text(json.dumps(dict(proof=proof,reference=refs,cases=cases),indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()
