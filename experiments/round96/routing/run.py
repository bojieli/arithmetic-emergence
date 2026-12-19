from pathlib import Path
from collections import deque
from array import array
from concurrent.futures import ThreadPoolExecutor
import tempfile,json,subprocess
def spanning():
 def adj(v):
  x,y,z=v
  for i in [-1,1]:
   yield (x+i)%10,y,z
   yield x,(y+i)%25,(z+i*x)%5
 def key(v):return (25*v[0]+v[1])*5+v[2]
 root=(0,0,0);dist={root:0};order=[];queue=deque([root])
 while queue:
  u=queue.popleft()
  for v in adj(u):
   if v in dist:continue
   assert u in adj(v)
   queue.append(v);dist[v]=dist[u]+1
   order.append((key(v),key(u)))
 assert len(order)==1249
 return list(reversed(order)),max(dist.values())
def schedule(D):
 # Packet from offset j departs at D+t+5(j-1). Each link j'≤j sees
 # this packet depart at D+t+5(j-1)+j-j'. Adjacent source groups are 6 ticks apart.
 end=0;count=0
 for size in [599,600]:
  for link in range(1,size+1):
   last=0
   for origin in range(link,size+1):
    t=D+1+5*(origin-1)+origin-link
    assert t>last
    last=t+5;count+=6
   if link==1:end=max(end,last+1)
 assert end==D+3601
 return dict(depth=D,deadline=end,transverse=1249*1200*6,axial=count)
def build(d):
 order,D=spanning()
 src=Path('../../round89/collision/meet.cpp').read_text()
 src=src.replace('int main(', 'const int edges[1249][2]={'+','.join('{%d,%d}'%x for x in order)+'};\nint main(')
 src=src.replace('fwrite(profile.data(),sizeof(double),N,stdout);','''if(t){
    fwrite(profile.data(),sizeof(double),N,stdout);
    for(int mode=0;mode<3;mode++){
     vector<double> work(u);
     for(auto &edge:edges){
      double *src=&work[edge[0]*N],*dst=&work[edge[1]*N];
      for(int w=0;w<N;w++)dst[w]+=mode==0?src[w]:(mode==1?(double)(float)src[w]:round(src[w]*1e10)*1.e-10);
     }
     for(int w=0;w<N;w++)profile[w]=.2*(mode==0?work[w]:(mode==1?(double)(float)work[w]:round(work[w]*1e10)*1.e-10));
     fwrite(profile.data(),sizeof(double),N,stdout);
    }
   }''')
 exe=d+'/sim'
 Path(exe+'.cpp').write_text(src)
 subprocess.run(['c++','-std=c++17','-O3',exe+'.cpp','-o',exe],check=True)
 return exe,schedule(D)
# Import the previously fixed detector without running its test driver.
exec(Path('../../round91/period/run.py').read_text().split('def score(L):')[0])
def score(L):
 N=5*L
 vals=array('d',subprocess.check_output([exe,str(L),'1']))
 ptr=0;rows=[]
 for a in range(-1,5):
  for b in range(-1,5):
   ref=None
   for i in range(4):
    frames=[[]]+[[vals[ptr+(4*t+i)*N+(w%N)] for w in range(-600,600)] for t in range(6)]
    n,value=detect(frames)
    if i==0:ref=frames
    err=max(abs(x-y) for u,v in zip(frames,ref) for x,y in zip(u,v))
    expected=None if min(a,b)<0 else (next(k for k in range(1,6) if 2*k%5==b)+1,a*b%5)
    rows.append(dict(L=L,a=a,b=b,mode=i,period=n,decision=value,expected=expected,correct=value==expected,error=err))
   ptr+=24*N
 assert ptr==len(vals)
 return rows
with tempfile.TemporaryDirectory() as d:
 exe,plan=build(d)
 print(plan,flush=True)
 with ThreadPoolExecutor(4) as pool:rows=sum(pool.map(score,[144,192,228,288,348,432,540]),[])
for i in range(4):
 g=[r for r in rows if r['mode']==i]
 print(i,max(r['error'] for r in g),sum(r['correct'] and r['expected']!=None for r in g),sum(r['correct'] and r['expected']==None for r in g))
Path('results.json').write_text(json.dumps(dict(plan=plan,rows=rows),indent=1))
