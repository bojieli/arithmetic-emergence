from pathlib import Path
s=Path('neutral.cpp').read_text()
s=s[:s.index(' cout<<"t core')]+''' cout<<"t local coherent10 coherent30 coherent50 E50 E100 rms100 D100\\n";
'''+s[s.index(' for(int t=0;'):]
s=s[:s.index(' if(t%int')]+''' if(t%int(round(2/dt))==0){
 cout<<setprecision(13)<<t*dt;
 int k=round(10/h);
 double local=0;
 for(int z=0;z<5;z++)local+=x[id(0,0,z)][k]*cos(2*p*z);
 cout<<" "<<local/5;
 for(double rad:{10.,30.,50.}){
  int k=round(rad/h); double first=0;
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int z=0;z<5;z++){
   double factor=(i==0?1.9021130325903068:.5877852522924738);
   int c=id(i,j,z);
   first+=x[c][k]*factor*cos(2*p*z);
  }
  cout<<" "<<first/M;
 }
 assert(!rev);
 double energy=0,moment=0,core=0;
 for(int k=1;k<=round(100/h);k++){
 double en=0;
 for(int c=0;c<M;c++){
 int j=c+(c/5%5==4?-20:5);
 core+=pow(x[c][k]-x[j][k],2)+pow((v[c][k]-v[j][k])/.4,2);
 auto u=x[c];
 double d=((k==1?-u[k]:u[k-2])-u[k+2]+8*(u[k+1]-u[k-1]))/(12*h)-u[k]*ir[k];
 en+=.5*(d*d+v[c][k]*v[c][k])-.25*(u[k]+r[k])*g[c][k];
 }
 en*=4*M_PI*h/M;
 if(k==round(50/h)||k==round(100/h))cout<<" "<<energy+en*.5;
 double q=en*(k==round(100/h)?.5:1.);
 energy+=q;moment+=q*r[k]*r[k];
 }
 cout<<" "<<sqrt(moment/energy)<<" "<<sqrt(core*h/M)<<endl;
 }
'''+s[s.rindex(' for(int c=0;c<M;c++)for(int k=1;k<=n;k++){'):]
Path('clock.cpp').write_text(s)
s=Path('../../round490/standing/run.py').read_text().split("if __name__")[0].replace("w=100.","w={'narrow':80.,'wide':120.}.get(tag,100.)").replace('./test','./clock').replace("seed=0,h=1,dt=.1","seed=4,h=2,dt=.2")
Path('run.py').write_text(s+'''
jobs=[config('fine',0,h=1,dt=.1),config('far',0,edge=1200,L=1400,c=.01),config('half',0,dt=.1),config('stand',0),config('ell01',.1),config('ell05',.5),config('rot',1),config('narrow',0),config('wide',0),config('seed0',0,seed=0),config('rot0',1,seed=0)]
Path('data').mkdir(exist_ok=True)
def solve(j):
    run(j)
    f='data/'+j[0]
    np.savez_compressed(f,y=np.loadtxt(f+'.txt',skiprows=1))
with ThreadPoolExecutor(6) as p:list(p.map(solve,jobs))
''')
