import sys
sys.path.insert(0,'../../round162/drift')
import run_drift as r
from run_drift import D,sp,json,tempfile,gzip
# Reconstruct the unwrapped relative slopes from the first two slots.
old=r.J
new=[]
for n,(a,b,g,af,quad) in enumerate(r.panels):
 x,y=old[af[0]][3:5];u,v=old[af[1]][3:5]
 new.append([(-a)%5 if a>=0 else -1,b,g,x+4*(u-x),y+4*(v-y)+3*D,198003+10307*n])
if __name__=='__main__':
 r.J=new
 with tempfile.TemporaryDirectory()as tmp,gzip.GzipFile('extra.gz','wb',mtime=0)as f:
  r.exe=tmp+'/send'
  sp.run(['c++','-O3','-std=c++17','../../round160/reference/send.cpp','-I../../round143/delivery','-o',r.exe],check=True)
  for i,job in enumerate(new):
   f.write((json.dumps([job,r.one(i)])+'\n').encode())
   print(i,flush=True)
