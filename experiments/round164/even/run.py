from pathlib import Path
import subprocess as sp,json,math,tempfile,sys,time,random
D=math.tau/6
rng=random.Random(3201901)
alpha=.467
beta=[rng.uniform(-math.pi,math.pi)for b in range(6)]
J={}
for b in (1,3,2,0,4,5):
 for a in (0,3,1,4,2,5):
  J[f'{a}{b}']=(4,a,b,.032,alpha,beta[b])
for a,b in ((3,1),(0,1),(3,-1),(-1,1),(-1,-1)):
 J[f'control{a}{b}']=(4,a,b,0 if min(a,b)>=0 else .032,alpha,beta[1])
J['drift']=(4,3,1,.032,alpha,beta[1]+math.pi)
J['phase0']=(4,0,3,.032,.871,-1.437)
J['phase1']=(4,1,3,.032,.871,-1.437)
for a in (0,3):J['fine'+str(a)]=(8,a,1,.032,alpha,beta[1])
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/six'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','six.cpp','-o',exe],check=True)
  for key,job in J.items():
   t=time.monotonic()
   p=Path(key+'.json')
   if 'resume' in sys.argv and p.exists():continue
   y=sp.run([exe],input=' '.join(map(str,job))+'\n',text=True,stdout=sp.PIPE)
   r=[list(map(float,row.split()))for row in y.stdout.splitlines()]
   print(key,y.returncode,round(time.monotonic()-t,3),r[3][:7]if len(r)>3 else None,flush=True)
   if y.returncode:break
   assert len(r)==9
   p.write_text(json.dumps([job,r]))
