from kinematics import *
from model import modes
def score(source,exe):
 q=json.loads(Path(source+'.json').read_text())
 def get(d,r,j,law):return next(z for z in q if (z['d'],z['r'],z['j'],z['law'])==(d,r,j,law))
 rows=[]
 for d in (8,32,64):
  for law in ('split','short','full'):
   for r in (1,2):
    def solve(j):
     w=coeff(r,1/d,j,.25)
     rho=get(d,r,j,law)['alpha']/w['alpha']
     R=w['R']/rho**2;B=w['beta']*rho**8
     txt='%s %s .01 4\n'%(B,w['delta'])
     vals=list(map(float,subprocess.check_output([exe],input=txt,text=True).split()))
     mu,mass,rad,ax,peak,part,count,err=vals
     assert abs(mass-1)<1.e-7 and err<1.e-8
     return dict(binding=-mu*w['Dperp']/R**2,boost=w['boost'],speed=w['speed'],alpha=w['alpha']*rho,
      peak=peak*w['fieldscale']*rho**3,mass=mass,error=err)
    rest=solve(0);move=solve(17 if r==1 else 19)
    rate=move['binding']/rest['binding']*move['boost']
    z=get(d,0,3,law)['alpha']/get(d,0,3,'full')['alpha']
    row=dict(d=d,r=r,law=law,rest=rest,move=move,rate=rate,relative_light=z,
       accepted=abs(rate-1)<.01 and z>.9 and max(rest['peak'],move['peak'])<.1)
    print(source,d,law,r,*(round(v,9) for v in (move['speed'],rate,z,move['peak'])),row['accepted'],flush=True)
    rows.append(row)
 return rows
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=Path(t)/'axis'
  subprocess.run(['c++','-O3','-std=c++17','axis.cpp','-o',exe],check=True)
  data={k:score(k,exe) for k in ('direct','tangent')}
 Path('binding.json').write_text(json.dumps(data,indent=1))
