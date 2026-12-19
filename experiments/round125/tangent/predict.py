import sys,json,subprocess
from pathlib import Path
sys.path.insert(0,str(Path('../../round122/width').resolve()))
from continuum import scaled,mean
from cases import design,K,fp,e
_,_,re,im,cell=design(2,False)
def run(s,taper,n):
 args=[n,taper,s,K,re,im,*cell,*[fp(t) for t in range(4)],*e]
 vals=subprocess.check_output([sys.argv[1]],input=' '.join(map(str,args))+'\n',text=True)
 return dict(zip(('phase','slope','centroid'),map(float,vals.split()),strict=True))
out={}
for s in (4.5,8.5,10,3,4,5,6,7.5):
 data={}
 for key,taper,n in (('taper',1,150),('bare',0,150),('large',1,170),('large_bare',0,170)):
  if n>150 and s!=10:continue
  data[key]=run(s,taper,n)
  print(s,key,data[key],flush=True)
 data['continuum']=mean(s,200)
 out[s]={d:{key:scaled(v,d) for key,v in data.items()} for d in ((44,56) if s in (4.5,8.5) else (48,))}
 Path('forecast.json').write_text(json.dumps(out,indent=1))
