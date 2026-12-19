import json,math,subprocess,tempfile
from pathlib import Path
from score import decode,est
p=json.loads(Path('passive.json').read_text())
eq=lambda x:len(set(x['weights']))==1
def levels(i):
 return next(r['S'][-2:] for k,r in p.items() if r['mode']==i and r['d']==2 and eq(r))
a,b=levels(0);c,d=levels(2)
ratio=(c-8*d)/(8*b-a)
delta=ratio+math.sqrt(ratio**2+2*ratio)
print('ratio',ratio,'delta',delta)
cases=[(k,v['weights'][0]/3) for k,v in p.items() if v['d']==2 and v['mode']==0]+[('compact',-1)]
with tempfile.TemporaryDirectory() as t:
 exe=t+'/mix'
 subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','mixed.cpp','-o',exe],check=True)
 req=str(ratio)+'\n'+''.join(f'{k} {r}\n' for k,r in cases)
 values=subprocess.check_output([exe],input=req,text=True)
out=[]
for line in values.splitlines():
 k,*vec=line.split()
 y=list(map(float,vec))
 r=decode(y[:283])
 alpha,e,x,xg,beta,f,y,yg=y[-8:]
 r.update(id=k,peak=est(alpha*x,beta*y),drift=r['estimates'][-2]-r['estimates'][-1])
 print(k,r);out.append(r)
Path('mixed.json').write_text(json.dumps(dict(delta=delta,ratio=ratio,rows=out),indent=1)+'\n')
