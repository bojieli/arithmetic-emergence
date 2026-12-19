from pathlib import Path
import json,math,random,itertools,tempfile,subprocess
def source():
 s=Path('sim.cpp').read_text().replace('#include "tile.inc"','#include "tile.inc"\n#include "cross.inc"')
 s=s.replace('double target[8],tol;for(double &t:target)cin>>t;cin>>tol;','Reader prototype;int start;')
 s=s.replace('while(cin>>a','while(cin>>start>>a')
 i=s.index('  Z kernel');j=s.index('   if(n==nt)break;')
 s=s[:i]+'''  Reader reader=prototype;
  double at=0,other=10,peak=0;int closest=-1;
  for(int n=0;n<=nt;n++){
   if(n>=start){
    Frame samples{};
    for(int k=0;k<9;k++){
     int ind=k<5?id(k,0,0,0):id(0,k-4,0,0);
     copy_n(u.begin()+ind,25,samples[k].begin());
    }
    Measurement rec=reader.receive(samples);
    if(rec.trigger){
     cout<<n<<" "<<rec.ready<<" "<<real(rec.filtered)<<" "<<imag(rec.filtered)<<" ";
     for(double x:rec.powers)cout<<x<<" ";
    }
    if(n==797)at=rec.mismatch;
    else if(rec.mismatch<other){other=rec.mismatch;closest=n;}
   }
''' +s[j:]
 return s.replace('if(abs(u[i]*gn*e)>1)abort();','peak=max(peak,abs(u[i]*gn*e));if(peak>1)abort();').replace('<<closest<<endl','<<closest<<" "<<peak<<endl')
def compile(t):
 exe=t+'/trial'
 subprocess.run(['c++','-std=c++17','-I.','-O3','-x','c++','-','-o',exe],input=source(),text=True,check=True)
 return exe
def design():
 W=json.load(open('launch.json'))[1]
 grid=list(itertools.product(range(5),repeat=4))
 for name,seed,nt in [('main',1958112,1600),('matched',1923420,32000),('long',19538812,64000),('controls',1952301,1600)]:
  rng=random.Random(seed)
  starts=random.Random(seed+214)
  for m in ([14,13,11,7,0] if name=='controls' else [15]):
   for a,b,c,d in (random.Random(seed+11).sample(grid,25) if name=='long'else grid):
    x,y,eta=[rng.uniform(-math.pi,math.pi)for _ in range(3)]
    fac=[1+.25*rng.uniform(-1,1)for _ in range(4)]
    if name=='matched' and (c,d)!=((2*a+b)%5,(a+3*b)%5):continue
    if m==0 and (a,c)!=(2,3):continue
    if m and any(v and not m&(1<<j)for j,v in enumerate([a,b,c,d])):continue
    scaled=[v*fac[j//2]for j,v in enumerate(W)]
    start=0 if name=='matched'else starts.randrange(6)
    yield name,[start,a,b,c,d,1,-1,m or 15,nt,.032 if m else 0,x,y,.181,eta,1,.1,*scaled]
def execute(exe,rows):
 cfg=json.load(open('config.json'))
 args=[cfg['target']+[cfg['tol']]+cfg['w']]+[j for name,j in rows]
 inp=''.join(' '.join(map(str,x))+'\n'for x in args)
 raw=subprocess.check_output([exe,'8'],input=inp,text=True).splitlines()
 assert len(raw)==len(rows)
 return [list(map(float,l.split()))for l in raw]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t,open('observations.jsonl','w')as f:
  jobs=list(design());exe=compile(t)
  for i in range(0,len(jobs),5):
   batch=jobs[i:i+5]
   for row in execute(exe,batch):f.write(json.dumps(row)+'\n')
   f.flush()
   if i%25==20 or batch[0][0]in ['matched','long']:print(i+5,batch[0][0],flush=True)
