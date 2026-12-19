from formula import *
from pathlib import Path
import json,random,subprocess,tempfile
def source():
 s=Path('field.cpp').read_text().split('int main')[0]
 s=s.replace('constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;', 'constexpr double eps=.125,dt=.025;double k,J,denom,lam,sixth,peak;')
 s=s.replace('/C','/denom').replace('h<2;h++','h<3;h++')
 s=s.replace('w=k*(h?.2:.8)','w=(h==2?J*lam:h==1?.2*k*(1-lam):k*(.8+.2*lam))')
 s=s.replace('-pow(eps,4)*pow(b,5)/gn','-sixth*pow(eps,4)*pow(b,5)/gn')
 assert 'h<3;h++' in s and 'double w=(h==2?' in s
 return s+'''int main(){
  int flip;double K0,amp,gamma,unit; W=20;
  cout<<setprecision(17);
  while(cin>>M>>twist>>flip>>K0>>gamma>>lam>>sixth>>unit){
   k=K0/64;J=1+K0-k;denom=12*(1+K0);S=24*12*W*M;
   Graph world(flip);int i=no(7,4,6,0);peak=0;
   for(int j=0;j<7;j++){
    cin>>amp;
    for(int sign:{1,-1}){
     State v{};v.u[i]=sign*amp*unit;
     peak=max(peak,abs(eps*v.u[i]));
     world.advance(v,0,gamma);
     for(auto x:v.u)peak=max(peak,abs(eps*r*x));
     cout<<v.u[i]/unit<<" ";
    }
   }
   if(peak>=1)abort();
   cout<<peak<<endl;
  }
 }'''
def cases():
 cases=[]
 for seed in (2491107,2497701):
  rng=random.Random(seed)
  for hidden in [False,True]:
   for m in range(1,13):
    for idx,name in enumerate(['blend','full','interior','small','off','free']):
     q=rng.choice([q for q in range(m)if q*12%m==0])
     K=rng.uniform(.17,.25)
     g=rng.uniform(.01,.06)if idx<4 else 0.
     lam=[0,1,rng.uniform(.02,.98),10**rng.uniform(-5,-3),rng.random(),rng.random()][idx]
     eta=rng.uniform(.5,1.5)if idx in [0,2,4]else 0
     t=rng.uniform(.8,1.2)if hidden else 1.
     job=[m,q,rng.randrange(2),K,g,lam,eta,t]
     cases.append([seed,hidden,name,1.,job])
     if seed==2491107 and not hidden and g:cases.append([seed,hidden,'weak',.01,job])
 for m,t in [(8,1.),(9,(9/8)**1.25)]:
  cases.append([0,True,'gain',1.,[m,0,0,.21,0,.1,1.,t]])
 K=.21
 e=exact(K,6,.04,.1,1.,1.,H)[0][1]
 for lam in [.1,.25]:
  ga=e/exact(K,6,1.,lam,1.,1.,H)[0][1]
  cases.append([0,False,'match',1.,[6,2,0,K,ga,lam,1.,1.]])
 random.Random(119728).shuffle(cases)
 return cases
if __name__=='__main__':
 jobs=cases()
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/sim'
  subprocess.run(['c++','-O3','-std=c++17','-I.','-x','c++','-','-o',exe],input=source(),text=True,check=True)
  data=''.join(' '.join(map(str,j+[level*h for h in H+[test]]))+'\n'for seed,hidden,name,level,j in jobs)
  rows=subprocess.check_output([exe],input=data,text=True).splitlines()
 obs=[];keys=[]
 for j,row in zip(jobs,rows,strict=True):
  v=list(map(float,row.split()));assert len(v)==15
  obs.append([j[1],j[3],v[:12]]);keys.append(j+[v[12:14],v[14]])
 Path('records.json').write_text(json.dumps(obs,separators=(',',':')))
 Path('key.json').write_text(json.dumps(keys,separators=(',',':')))
