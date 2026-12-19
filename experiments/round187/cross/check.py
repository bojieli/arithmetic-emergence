from pathlib import Path
import math,cmath,json,subprocess as sp,tempfile,gzip
s=Path('send.cpp').read_text()
cpp=s[:s.index('int main(')]+'''int main(){
int d=8,law=1,q=1,L=35,range=14,B=L/2+range;
double gam=.032,e=1./d,k=K*e*e,h=1+K-k,dt=.2*e;
int a,b,c,D;double phi,eta,W[8];
cout<<setprecision(17);
while(cin>>a>>b>>c>>D>>phi>>eta){
for(double &x:W)cin>>x;
''' +s[s.index(' using Row='):s.index(' auto ii=')]+'''
for(int j=range;j<range+L;j++)for(int i=0;i<125;i++){
 int x=i/25,y=i/5%5,z=i%5,w=(j-range)%5;
 double pulse[4]={double(x==a&&y==0)*cos(delta*z+phi),double(y==b)*cos(delta*(z+w)+phi),double(x==c&&y==0)*cos(2*delta*z+eta),double(y==(3*D)%5)*cos(delta*(2*z+w)+eta+.181)};
 for(int t=0;t<4;t++){u[j][i]+=.1*W[2*t]*pulse[t];p[j][i]+=.1*W[2*t+1]*pulse[t];}
}
''' +s[s.index(' array<array<int,4>,125> links;'):s.index(' Z h1[5]')]+'''
for(int n=0;n<=799;n++){
 if(n>=795){
  Z signal{};
  for(int j=0;j<L;j++)for(double x:u[range+j])signal+=polar(2./(L*125),-delta*(j%5))*x;
  cout<<real(signal)<<" "<<imag(signal)<<" ";
 }
 if(n==799)break;
''' +s[s.index('  int lo=0,hi=2*range'):s.index('  if(n>=26*40')]+s[s.index('  for(int w=lo+5;'):].rstrip()[:-1]+'''
cout<<endl;
}
}
'''
Path('cross.cpp').write_text(cpp)
with gzip.open('../../round186/snapshot/data.gz')as f:q,m,jobs,raw=json.loads(next(f))
assert (q,m)==(1,15)
payload=''.join(' '.join(map(str,job[:4]+job[9:11]+job[15:]))+'\n'for job in jobs)
if __import__('sys').argv[1:]!=['scores']:
 with tempfile.TemporaryDirectory()as d:
  sp.run(['c++','-O3','-std=c++17','cross.cpp','-o',d+'/sim'],check=True)
  Path('measurements.txt').write_text(sp.check_output([d+'/sim'],input=payload,text=True))
values=[list(map(float,row.split()))for row in Path('measurements.txt').read_text().splitlines()]
assert len(values)==625
scale=json.loads(Path('../../round186/snapshot/launch.json').read_text())[0][2]*.032*.01
levels=[abs(cmath.exp(1j*k*math.tau/5)+cmath.exp(.181j))for k in range(5)]
def decision(z):
 k=min(range(5),key=lambda i:abs(levels[i]-abs(z)/scale))
 return k if abs(levels[k]-abs(z)/scale)<.09 else 5
dif=[];correct=0
for job,r,v in zip(jobs,raw,values):
 for i in range(0,10,2):
  a,b=[complex(*z[i:i+2])for z in [r,v]]
  dif.append(abs(a-b));assert decision(a)==decision(b)
  if i==4:correct+=decision(b)==(job[0]*job[1]-job[2]*job[3])%5
print(len(dif),max(dif),correct)
assert len(dif)==3125 and max(dif)<1e-13 and correct==625
