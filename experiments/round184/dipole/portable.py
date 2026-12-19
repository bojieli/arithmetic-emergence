from pathlib import Path
import math,sys,hashlib,subprocess,shutil,json,tempfile
here=Path(__file__).resolve().parent
base=here.parents[1]
def same(a,b,where='root'):
 if isinstance(a,dict):
  if not isinstance(b,dict) or set(a)!=set(b):raise ValueError(where)
  for k,v in a.items():same(v,b[k],where+'/'+k)
 elif isinstance(a,list):
  if not isinstance(b,list) or len(a)!=len(b):raise ValueError(where)
  for j,v in enumerate(a):same(v,b[j],where+'/'+str(j))
 elif isinstance(a,(float,int)):
  if not math.isclose(a,b,abs_tol=1e-19,rel_tol=1e-10):raise ValueError(f'{where} {a} vs {b}')
 elif a!=b:raise ValueError(where)
def run():
 with tempfile.TemporaryDirectory() as temp:
  expected={}
  work=Path(temp)/here.relative_to(base)
  for line in (here/'portable.sha256').read_text().splitlines():
   digest,name=line.split('  ',1)
   p=Path(name)
   if p.is_absolute() or '..' in p.parts:raise ValueError(name)
   a=base/p
   if hashlib.sha256(a.read_bytes()).hexdigest()!=digest:raise ValueError(name)
   b=Path(temp)/p
   b.parent.mkdir(exist_ok=True,parents=True)
   if a.parent==here and a.suffix=='.json' and a.stem!='prediction':expected[a.name]=a
   else:shutil.copyfile(a,b)
  scripts=['score.py','evaluate.py','compare.py'] if (work/'score.py').exists() else ['analyze.py']
  for script in scripts:subprocess.run([sys.executable,'-B',script],check=True,cwd=work,stdout=subprocess.DEVNULL)
  if not expected:raise ValueError('no expected output')
  for name,a in expected.items():same(json.loads(a.read_text()),json.loads((work/name).read_text()),name)
  print(here.name,len(expected),'rescored products match')
if __name__=='__main__':run()
