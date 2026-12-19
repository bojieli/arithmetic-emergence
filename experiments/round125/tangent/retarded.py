from pathlib import Path
import sys,subprocess,json,runpy
sys.path.insert(0,str(Path('../../round122/width').resolve()))
from continuum import scaled
from cases import design,fp,e,K
source=runpy.run_path('../../round111/scale/cases.py')
beta=source['curvature'](True)
_,_,re,im,cell=design(2,False)
def one(d,s,n):
 args=[150,1,s,K,re,im,*cell,*[fp(t) for t in range(4)],*e,d,beta,n]
 vals=subprocess.check_output([sys.argv[1]],input=' '.join(map(str,args))+'\n',text=True)
 out=scaled(dict(zip(('phase','slope','centroid'),map(float,vals.split()),strict=True)),d)
 print(s,d,n,out,flush=True)
 return out
results={}
for width,d in [(8.5,56),(4.5,56),(8.5,44),(4.5,44)]+[(s,48) for s in (3,4,5,6,7.5,10)]:
 results.setdefault(width,{})[d]=one(d,width,400)
 if d==56 and width==8.5:
  results[width]['check']=one(d,width,800)
 Path('retarded.json').write_text(json.dumps(results,indent=1))
