from pathlib import Path
import subprocess,tempfile,json
periods=[10,12,14,16,20,24,28,30,40,42,56,60]
def jobs():
 for w in periods:
  for gam in [.032,0]:
   for h in [.01,.1,1]:yield ('main',w,gam,h,0,0)
 for w in [10,14,28,42,60]:
  for gam in [.032,0]:
   for tag,h,offset,pair in [('translate',1,3,0),('pair',1,0,1),('none',0,0,0),('negative',-1,0,0)]:
    yield (tag,w,gam,h,offset,pair)
def source():
 s=Path('cover.cpp').read_text().split('Z measure')[0]
 s=s.replace('constexpr int S=10000;', 'int W,S;double peak=0;').replace('using Field=array<double,S>;', 'struct Field:vector<double>{Field():vector<double>(S){}};')
 s=s.replace(')*10+(w+10)%10',')*W+(w+W)%W').replace('i/500','i/(50*W)').replace('i/50%10','i/(5*W)%10').replace('i/5%10','i/5%W').replace('w>=10','w>=W')
 s=s.replace('l/500','l/(50*W)').replace('l/50%10','l/(5*W)%10').replace('l/5%10','l/5%W')
 s=s.replace('int to[S][6][3];','vector<array<array<int,3>,6>> to;').replace('Graph(int flip){','Graph(int flip):to(S){')
 s=s.replace('if(abs(eps*gn*s.u[i])>=1)abort();','peak=max(peak,abs(eps*gn*s.u[i]));if(peak>=1)abort();')
 s+='''int main(){
  cout<<setprecision(17);
  int offset,pair;double gam,h;
  while(cin>>W>>gam>>h>>offset>>pair){
   S=1000*W;Graph a(0),b(1);State u{},v{};peak=0;
   int origin=no(5,5,W/2+offset,0);
   for(int z=0;z<5;z++){
    u.u[origin+z]=h;
    if(pair)u.u[no(15,5,W/2+offset,z)]=h;
   }
   v=u;
   for(int n=0;n<=70;n++){
    cout<<u.u[origin]<<" "<<v.u[origin]<<" ";
    if(n==70)break;
    a.advance(u,n,gam);b.advance(v,n,gam);
   }
   cout<<peak<<endl;
  }
 }
'''
 return s
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as d, open('data.jsonl','w')as f:
  exe=d+'/run'
  subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=source(),text=True,check=True)
  with subprocess.Popen([exe],text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE)as p:
   for i,j in enumerate(jobs()):
    p.stdin.write(' '.join(map(str,j[1:]))+'\n');p.stdin.flush()
    v=list(map(float,p.stdout.readline().split()));assert len(v)==143
    f.write(json.dumps([j,v[::2][:-1],v[1::2],v[-1]])+'\n');f.flush()
    if i%6==5:print(i+1,flush=True)
   p.stdin.close();assert p.wait()==0
