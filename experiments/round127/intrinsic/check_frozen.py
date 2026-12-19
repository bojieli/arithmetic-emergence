from run import *
import subprocess,tempfile
from evolve import ref
source=json.loads(Path('results.json').read_text())
jobs=[]
for t in source:
 if t['d']not in [1,8,32]or t['N0']!=1 or t['mesh']!=.005:continue
 if t['d']==1 and t['law']=='fixed_action':continue
 for row in t['obs'][:5]:
  for beta,charged in ((0,0),(1,0),(1,1)):
   jobs.append((t,row,beta,charged))
delta=1e-5
req=''.join(f"{t['d']} {ch} {b} {x['m']} {delta*s}\n"for t,x,b,ch in jobs for s in (1,-1))
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/check'
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off','../../round126/time/evolve.cpp','-o',exe],check=True)
 raw=iter(subprocess.check_output([exe],text=True,input=req).splitlines())
out=[]
for t,x,b,ch in jobs:
 a,z=([float(v)for v in next(raw).split()]for i in range(2))
 y=[(i-j)/2 for i,j in zip(a[1:],z[1:])]
 d=t['d'];w,tmpl=ref(d,x['m'],ch,b)
 freq=math.acos(math.fsum(i*(l+r)for l,i,r in zip(y,y[1:],y[2:]))/(2*math.fsum(i*i for i in y[1:-1])))/.8
 if not (b or ch):
  base=freq
 elif not ch:
  sext=freq
 else:
  val=(sext-freq)/t['detuning'];isolated=(sext-base)/t['detuning']
  out.append(dict(source=t['source'],d=d,law=t['law'],radius=x['radius'],weak=t['weak'],pred=x['total'],meas=val,err=abs(val-x['total']),isolated_pred=x['sextic'],isolated_meas=isolated,isolated_err=abs(isolated-x['sextic'])))
assert next(raw,None)==None
Path('frozen.json').write_text(json.dumps(out,indent=1))
print(len(out),max(t['err']for t in out),max(t['isolated_err']for t in out))
for x in out:
 if x['source']==1 and x['radius']==0:print(x)
