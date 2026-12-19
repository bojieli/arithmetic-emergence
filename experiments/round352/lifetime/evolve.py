from pathlib import Path
import tempfile,subprocess as sp,json,gzip
s=Path('solver.cpp').read_text().replace('p.read(inp)&&N==1','p.read(inp)&&p.N==N').replace('bool stat=','double mu=0;bool stat=').replace('double scale=mode=="stat"?1.:1.1','mu=p.mu;double scale=mode=="stat"?1.:1.+delta')
s=s[:s.index(' int d=lround')]+'''
 vector<int> det;for(double r:{100.,200.,400.,800.})det.push_back(lround(r/h));
 V Es(4),Em(4),M(4),ys(4),qm(4),ps(4),pm(4);
 cout<<setprecision(16);stride=lround(2/dt);
'''+s[s.index(' for(int m=0;m<=steps;m++'):s.index('  int i=m-2*d;')]+'''
 auto vel=[&](int j){return (next[j]-old[j])/(2*dt);};
 auto ud=[&](int j){return Z(0,1)*((u[j+1]+u[j-1]-2.*u[j])/(h*h)+(mu+v[j]*ir[j])*u[j]);};
 for(int k=0;k<4;k++){
  int j=det[k];
  double ss=-.5*(vel(j)+vel(j+1))*(v[j+1]-v[j])/h;
  double mm=-real(conj(ud(j)+ud(j+1))*(u[j+1]-u[j]))/h;
  double qq=2.*imag(conj(u[j])*u[j+1])/h;
  if(m){Es[k]+=.5*dt*(ps[k]+ss);Em[k]+=.5*dt*(pm[k]+mm);M[k]+=.5*dt*(qm[k]+qq);}
  ps[k]=ss;pm[k]=mm;qm[k]=qq;
 }
 if(m%stride==0){
  cout<<m*dt<<" "<<norm(u[1])/(h*h)<<" "<<v[1]/h;
  double K=0,A=0,E=0,core=0;int k=0;
  for(int j=1;j<=det[3];j++){
   double r=h*j,q=norm(u[j]),phi=v[j]*ir[j];
   auto edge=[&](int i){return norm(u[i]-u[i-1])+.5*pow(v[i]-v[i-1],2);};
   E+=.5*(edge(j)+edge(j+1))/h+h*(.5*pow(vel(j),2)+beta*pow(phi,6)*r*r/6-(mu+phi)*q);
   A+=h*q;if(r<=10)core+=h*q;
   if(j==det[k]){
    cout<<" "<<A<<" "<<E<<" "<<Es[k]<<" "<<Em[k]<<" "<<M[k]<<" "<<ps[k]<<" "<<pm[k]<<" "<<vel(j)<<" "<<(v[j+1]-v[j-1])/(2*h);
    ++k;
   }
  }
  cout<<" "<<core<<" "<<mu<<"\\n";
 }
'''+s[s.index('  if(m==steps)break;'):s.index(' for(int i=start;i<=end;i++)cout')]+ '}\n'
Path('time.cpp').write_text(s)
exec(Path('radial.py').read_text().split(' def inertia(')[0]+' return r,a,b,mu,K,K+H+V-Q\n')
def prepare(tmp,N):
 r,a,b,mu,K,E=solve(N,5,.005)
 with open(tmp+'/profiles.txt','w')as f:
  print(N,len(r),mu,K,E,file=f)
  for x,y,z in zip(r,a,b):print(x,y if abs(y)>1e-288 else 0.,z,file=f)
def run(jobs):
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/time';sp.run(['c++','-O3','-std=c++17','time.cpp','-o',exe],check=True)
  for key,N,h,T,R,delta in jobs:
   prepare(tmp,N)
   args=['breathe',N,R,h,T,.5,0,delta]
   raw=sp.check_output([exe,*map(str,args)],cwd=tmp)
   Path(key+'.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0));print(key,flush=True)
if __name__=='__main__':
 jobs=[(f'L{N}',N,.25,4800,5200,.03) for N in [1,1.084,1.125]]
 jobs.extend((f'S{N}',N,.25,4800,5200,0)for N in [1,1.084,1.125])
 jobs.extend((f'C{N}',N,.5,4800,5200,.03)for N in [1,1.084,1.125])
 run(jobs)
