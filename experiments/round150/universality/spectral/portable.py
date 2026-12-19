from pathlib import Path
import sys,json,hashlib,shutil,tempfile,subprocess,math
here=Path(__file__).resolve().parent
base=here.parents[2]
def same(a,b,name):
 if isinstance(a,dict):
  if not isinstance(b,dict) or a.keys()!=b.keys():raise ValueError(name+' dictionary keys')
  for k,v in a.items():same(v,b[k],name+'.'+str(k))
 elif isinstance(a,list):
  if not isinstance(b,list) or len(a)!=len(b):raise ValueError(name+' length')
  for j,(x,y) in enumerate(zip(a,b)):same(x,y,name+'['+str(j)+']')
 elif isinstance(a,(float,int)):
  if not math.isclose(a,b,abs_tol=1e-19,rel_tol=1e-11):raise ValueError(f'{name}: {a} vs {b}')
 elif a!=b:raise ValueError(name)
def main():
 with tempfile.TemporaryDirectory() as temp:
  files={}
  for line in (here/'portable.sha256').read_text().splitlines():
   digest,name=line.split('  ',1)
   p=Path(name)
   if p.is_absolute() or '..' in p.parts:raise ValueError(name)
   src=base/p
   if hashlib.sha256(src.read_bytes()).hexdigest()!=digest:raise ValueError('hash mismatch '+name)
   tgt=Path(temp)/p;tgt.parent.mkdir(parents=True,exist_ok=True)
   if src.parent==here and src.suffix=='.json' and src.stem in ('summary','original','original-raw','spectral','spectral-raw'):
    files[src.name]=src
   else:shutil.copyfile(src,tgt)
  work=Path(temp)/here.relative_to(base)
  for script in ['score.py','evaluate.py']:
   subprocess.run([sys.executable,'-B',script],cwd=work,check=True,stdout=subprocess.DEVNULL)
  if len(files)!=5:raise ValueError('incomplete manifest')
  for f,reference in files.items():
   same(json.loads(reference.read_text()),json.loads((work/f).read_text()),f)
  print('R150 uniform and spectral controls passed, five JSON products rescored from raw data')
if __name__=='__main__':main()
