from run import *
import math,random
def kernel():
 s=source().split('int main()')[0]
 s=s.replace('constexpr double eps=.125,dt=.025,k=K*eps*eps,J=1+K-k;', '''constexpr double eps=.125;
 double dt,k,J,modelC;
 void params(double w,double stepSize){
   dt=stepSize;k=w*eps*eps;J=1+w-k;modelC=12*(1+w);
 }
 ''').replace('/C','/modelC')
 return s
def simcode():
 return kernel()+'''int main(){
 cout<<setprecision(17);
 int flip;double h,w,delta;
 while(cin>>W>>flip>>h>>w>>delta){
  S=W*1000;params(w,delta);Graph world(flip);
  State u{};int m=no(5,5,W/2,0);peak=0;
  u.u[m]=h;
  for(int i=0;i<=140;i++){
   cout<<u.u[m]<<" ";
   if(i<140)world.advance(u,i,.032);
  }
  cout<<peak<<endl;
 }
}
'''
def tasks():
 rng=random.Random(213445913)
 rows=[]
 for batch in [0,1]:
  for w in [*range(30,71,2),72,76,82,90]:
   for q in [0,1]:
    rows.append([batch,w,q,.001,rng.uniform(.17,.25),rng.uniform(.02375,.02625)])
 rng.shuffle(rows)
 return rows
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/run'
  subprocess.run(['c++','-O3','-std=c++17','-I.','-x','c++','-','-o',exe],input=simcode(),text=True,check=True)
  jobs=tasks()
  args=''.join(' '.join(map(str,a[1:]))+'\n'for a in jobs)
  lines=subprocess.check_output([exe],input=args,text=True).splitlines()
  noise=random.Random(2134098)
  pairs=[]
  for j,line in zip(jobs,lines,strict=True):
   v=list(map(float,line.split()));assert len(v)==142
   z=[0.]+[noise.gauss(0,1)for i in range(140)]
   for sd in ([0] if j[0]==0 else [0,1e-12,1e-10]):
    pairs.append(([x+sd*e for x,e in zip(v[:-1],z)],j+[sd,v[-1]]))
  noise.shuffle(pairs)
  Path('traces.json').write_text(json.dumps([r for r,k in pairs],separators=(',',':')))
  Path('key.json').write_text(json.dumps([k for r,k in pairs],separators=(',',':')))
