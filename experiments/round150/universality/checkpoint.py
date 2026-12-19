"""Rescore checkpoint 169 with only Python 3.10+; no writes to research records."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import subprocess as sp,sys,json,math,shutil
here=Path(__file__).resolve().parent
base=here.parents[1]
snap=here/'checkpoint169'
arms='main weak off half large veryearly early front tail late fine reverse halfsource other'.split()
def compare(a,b,name):
 if isinstance(a,dict):
  if not isinstance(b,dict) or a.keys()!=b.keys():raise ValueError(name+' keys')
  for k,x in a.items():compare(x,b[k],name+'.'+str(k))
 elif isinstance(a,list):
  if not isinstance(b,list) or len(a)!=len(b):raise ValueError(name+' length')
  for i,(x,y) in enumerate(zip(a,b)):compare(x,y,name+'['+str(i)+']')
 elif isinstance(a,(int,float)):
  if not math.isclose(a,b,rel_tol=1e-11,abs_tol=1e-19):raise ValueError(f'{name} {a!r} vs {b!r}')
 elif a!=b:raise ValueError(name)
def main():
 with TemporaryDirectory() as tmp:
  work=Path(tmp)
  for line in (snap/'files.sha256').read_text().splitlines():
   digest,name=line.split('  ',1)
   p=Path(name)
   if p.is_absolute() or '..' in p.parts:raise ValueError(name)
   f=base/p
   if sha256(f.read_bytes()).hexdigest()!=digest:raise ValueError('Hash mismatch '+name)
   (work/p).parent.mkdir(parents=True,exist_ok=True)
   shutil.copyfile(f,work/p)
  w=work/'round150/universality'
  shutil.copyfile(w/'checkpoint169/fineweak-strength.log',w/'motion/fineweak.log')
  def run(sub,script,*args):
   sp.run([sys.executable,'-B',script+'.py',*args],cwd=w/sub,stdout=sp.DEVNULL,check=True)
  def check(sub,outputs):
   for f in outputs:
    target=snap if sub=='motion' and f in ('comparison','summary') else here/sub
    name=f+'.json'
    compare(json.loads((target/name).read_text()),json.loads((w/sub/name).read_text()),sub+'/'+name)
   print('R150 '+sub+' passed, '+str(len(outputs))+' score files checked',flush=True)
  for sub in ('rest','motion','emitter'):
   for name in (w/sub).glob('*.json'):
    if name.stem not in ('gauss','retarded','launches','targets'):name.unlink()
  run('rest','score')
  check('rest',['blend1','blend2','blend1large','blend2large','blend2half','summary'])
  run('motion','score',*arms)
  run('motion','evaluate',*arms)
  run('motion','compare')
  check('motion',arms+[name+'-raw' for name in arms]+['summary','comparison'])
  run('emitter','score')
  check('emitter',['summary'])
if __name__=='__main__':main()
