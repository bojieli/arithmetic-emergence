import run
from run import *
def latejobs():
 rng=random.Random(195083269)
 for name,j in design():
  if name in ['matched','long']:continue
  v=j.copy();v[0]=rng.randint(6,605)
  v[10],v[11],v[13]=[rng.uniform(-math.pi,math.pi)for _ in range(3)]
  W=json.load(open('launch.json'))[1]
  f=[rng.uniform(.75,1.25)for i in range(4)]
  v[16:]=[x*f[k//2]for k,x in enumerate(W)]
  yield name,v
  if name=='main'and j[3]==2 and j[4]==3:yield 'short',[rng.randint(606,796)]+v[1:]
def latesource():
 short=json.load(open('short.json'))
 s=Path('cross.inc').read_text()
 s=s.replace('double target',('double w25[25]={'+','.join(map(str,short['25']))+'},w50[50]={'+','.join(map(str,short['50']))+'};\n double target'))
 s=s.replace('bool trigger=false,ready=false;','bool trigger=false;int ready=0;')
 s=s.replace('r.ready=filled==793;', 'r.ready=filled>=793?100:filled>=393?50:filled>=193?25:0;')
 s=s.replace('for(int i=0;i<100;i++)r.filtered+=weights[i]*history[(next+8*i)%793];','''{
   int n=r.ready;
   auto w=n==100?weights:n==50?w50:w25;
   for(int j=0;j<n;j++)r.filtered+=w[j]*history[(next+8*(100-n+j))%793];
  }''')
 return source().replace('#include "cross.inc"',s)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t,open('late.jsonl','w')as f:
  exe=t+'/late'
  subprocess.run(['c++','-I.','-std=c++17','-O3','-x','c++','-','-o',exe],input=latesource(),text=True,check=True)
  jobs=list(latejobs())
  for i in range(0,len(jobs),25):
   for r in execute(exe,jobs[i:i+25]):f.write(json.dumps(r)+'\n')
   print(i+25,flush=True)
