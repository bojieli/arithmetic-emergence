"""Re-score stored measurements, or pass --fresh to reacquire all CPU observations first."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys,math,json,hashlib
from score import decode
base=Path(__file__).resolve().parent
assert Path.cwd()==base
fresh='--fresh' in sys.argv
def py(s):subprocess.run([sys.executable,s+'.py'],check=True,stdout=subprocess.DEVNULL)
def acquire(compiler,name,path,source=None,keep=None,fail=False):
 exe=compiler+'/'+name
 subprocess.run(['c++','-std=c++17','-O3','-ffp-contract=off',name+'.cpp','-o',exe],check=True)
 req=Path(source).read_text() if source else ''
 if keep:req=''.join(l+'\n' for l in req.splitlines() if l.split()[0] in keep)
 r=subprocess.run([exe],input=req,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 if fail:
  assert r.returncode==1 and 'indefinite' in r.stderr
 else:
  if r.returncode:raise RuntimeError(r.stderr)
 Path(path).write_text(r.stdout)
 print(name,'acquired',flush=True)
def load(s):return json.loads(Path(s+'.json').read_text())
def save(s,v):Path(s+'.json').write_text(json.dumps(v,indent=1,allow_nan=False)+'\n')
def vals(s,tag):
 return [l.split()[1:] for l in Path(s+'.txt').read_text().splitlines() if l.split()[0]==tag]
def fits(s):
 v={}
 for tag in ['iter','moments','temporal','signal']:
  v[tag]=[list(map(float,u)) for u in vals(s,tag)]
 a=vals(s,'coefficient')[0];v['degree']=len(a)-1
 if s!='hidden':
  r=vals(s,'row')
  for j,key in [(-2,'fit'),(-1,'truth')]:
   x=[float(z[j]) for z in r]
   v[key]=decode([x[0]]+[(x[t]+x[t-1])/2 for t in range(4,1129,4)])
 v['passed']=v['moments'][0][0]<1e-11 and all(e[-2]<1e-9 for e in v['temporal'])
 return v
def checks():
 for name in ['protocol','active','ambiguity','wide','direction','hidden','hidden-normalization']:
  digest,path=Path(name+'.sha256').read_text().split()
  assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
checks()
with TemporaryDirectory() as tmp:
 if fresh:
  py('cases')
  acquire(tmp,'pulse','records.txt','requests.txt')
  acquire(tmp,'audit','audit.txt')
  acquire(tmp,'high','high.txt','requests.txt',{'r02','r11','r03'})
  py('holdout')
  acquire(tmp,'active','active.txt','active-requests.txt')
 for s in ['score','audit','high','active','mixed']:py(s)
 if fresh:
  acquire(tmp,'first','pivot-failure.txt',fail=True)
  acquire(tmp,'moments','moments.txt')
  acquire(tmp,'wide','wide.txt')
  py('dircases')
  acquire(tmp,'direction','direction.txt','dir-requests.txt')
  acquire(tmp,'positive','positive.txt','dir-requests.txt')
  acquire(tmp,'hidden','hidden.txt')
 for s in ['direction','positive']:py(s)
out={s:load(s) for s in ['passive','high','active','audit','mixed','direction','positive']}
out.update({s:fits(s) for s in ['moments','wide','hidden']})
save('results',out)
print('ordinary returns',sum(r['passed'] for r in out['passive'].values() if not r['mode']))
print('ordinary active',sum(r['passes'] for r in out['active'].values() if not r['mode']))
print('marked axis',sum(r['d']==r['estimate'] for r in out['direction'] if r['m']==600 and r['mode'] in (0,3)))
print('moment targets',*[out[k]['passed'] for k in ['moments','wide','hidden']])
