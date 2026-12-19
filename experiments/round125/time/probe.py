from spectral import *
from tempfile import TemporaryDirectory
import subprocess
with TemporaryDirectory()as tmp:
 exe=tmp+'/probe'
 subprocess.run(['c++','-std=c++17','-ffp-contract=off','-O3','probe.cpp','-o',exe],check=True)
 vec=' '.join(str(x)for r in range(-1,3) for x in band(r)[1])
 raw=subprocess.check_output([exe],input=vec,text=True)
rows=[]
for line in raw.splitlines():
 fields=line.split()
 d,r,j,f,beta=map(int,fields[:5]);phi=D(fields[5])
 coarse,fine,tr=map(float,fields[6:])
 lam=K*band(r)[0]/(d*d)+axial(d,D(j)*D(str(math.tau))/100)
 pred=float(omega(d,lam,r,phi,beta,D('.001'),bool(f)))
 actual=math.acos(min(1,tr/2))*d/.8
 rows.append(dict(d=d,r=r,j=j,static=bool(f),beta=beta,phi=float(phi),coarse=coarse,fine=fine,tr=tr,trace_err=abs(tr-2*math.cos(.8*pred/d)),pred=pred,actual=actual,err=abs(actual-pred)))
print(len(rows),max(x['trace_err']for x in rows))
for group in [True,False]:
 valid=[x for x in rows if bool(x['pred'])==group]
 print(len(valid),max(valid,key=lambda x:x['err']))
Path('probe.json').write_text(json.dumps(rows,indent=1))
