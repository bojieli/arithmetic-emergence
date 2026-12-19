from pathlib import Path
import itertools,random,subprocess,tempfile,array,json,math,sys
def source():
 s=Path('sim.cpp').read_text().replace('#include "tile.inc"','#include "tile.inc"\n#include "local.inc"')
 s=s.replace('  Z start=world.signal(u);','  double peak=0;')
 s=s.replace('if(abs(u[i]*gn*e)>1)abort();','peak=max(peak,abs(u[i]*gn*e));if(peak>1)abort();')
 s=s[:s.index('   if(n+1>=795)')]+'''   if((n+1)%8==5){
    Z values[5]{};
    for(int x=0;x<5;x++)for(int y=0;y<5;y++){
     Z coeff{};
     for(int w=0;w<5;w++)coeff+=world.mean(u,id(x,y,w,0))*world.weights[w]*125.;
     for(int j=0;j<5;j++)if(panel(x,y,j))values[j]+=coeff;
    }
    for(int j=0;j<5;j++)values[j]/=countxy[j];
    fwrite(values,sizeof(Z),5,stdout);
   }
  }
  fwrite(&peak,8,1,stdout);
 }
}
'''
 return s
def design():
 W=json.load(open('launch.json'))[1]
 rng=random.Random(7198025)
 jobs=[]
 for m in [15,14,13,11,7,0]:
  for a,b,c,d in itertools.product(range(5),repeat=4):
   if m==0:
    if a!=2 or c!=3:continue
   elif any(x and not (m&(1<<i)) for i,x in enumerate([a,b,c,d])):continue
   x,y=[rng.uniform(-math.pi,math.pi)for _ in range(2)]
   jobs.append([a,b,c,d,1,-1,m or 15,1597,.032 if m else 0,x,y,.181,1,1,.1,*W])
 rng.shuffle(jobs)
 return jobs
def compile(t):
 exe=t+'/trial'
 subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=source(),text=True,check=True)
 return exe
def run(exe,batch):
 args=''.join(' '.join(map(str,b))+'\n'for b in batch)
 raw=subprocess.check_output([exe],input=args.encode())
 assert len(raw)==len(batch)*8*2001
 return raw
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t,open('frames.bin','wb')as f:
  exe=compile(t)
  jobs=design()
  for i in range(0,len(jobs),25):
   f.write(run(exe,jobs[i:i+25]));f.flush();print(i+25,flush=True)
