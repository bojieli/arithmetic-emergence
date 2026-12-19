from pathlib import Path
import tempfile,subprocess as sp,json,gzip
s=Path('mode.cpp').read_text().rsplit('}',1)[0]+r"""
 vector<X> rhs(n+1);
 double core=0;
 ofstream aux("init.txt");aux<<setprecision(17)<<n<<" "<<mu<<"\n";
 for(int j=1;j<n;j++){
  double a=real(x[j].a/scale),b=real(x[j].b/scale),c=sq*real(x[j].z/scale),r=h*j;
  if(r<=10)core+=2*h*U[j]*a;
  rhs[j]={a*c/(2*r),b*c/(2*r),((a*a-b*b)/(2*r)-5*beta*pow(W[j],3)*c*c/pow(r,4))/sq};
  aux<<U[j]<<" "<<W[j]<<" "<<a<<" "<<c<<"\n";
 }
 wall=0;w*=2.;
 for(int j=1;j<n;j++){
  double r=h*j,phi=W[j]/r,m=2*l-phi-mu;
  B[j]=Mat{m,-w,-sq*U[j]/r,m,0,2*l+5*beta*pow(phi,4)-w*w-(j==n-1?l*ratio(w):Z(0))}.fac(B[j-1],l*l);
  x[j]=B[j]*(rhs[j]+x[j-1]*l);
 }
 for(int j=n-1;j>=1;j--)x[j]=x[j]+B[j]*(x[j+1]*l);
 double vel=abs(x[n-1].z*w)*sq,E=w.real()*.5*I;
 cout<<N<<" "<<R<<" "<<h<<" "<<core<<" "<<E<<" "<<vel<<" "<<vel/(core*core)<<" "<<.5*vel*vel/(E*E)<<"\n";
}
"""
Path('forced.cpp').write_text(s)
t=Path('time.cpp').read_text()
t=t[:t.index('  Profile p;')]+'''
  ifstream aux("init.txt");int M;aux>>M>>mu;double mass=0;
  for(int j=1;j<=n;j++){
   if(j<M){
    double U,W,a,c;aux>>U>>W>>a>>c;
    u[j]=U+delta*a;v[j]=W+delta*c;mass+=h*norm(u[j]);
   }else{u[j]=0;v[j]=v[j-1];}
  }
  for(auto &z:u)z/=sqrt(mass);
 }
'''+t[t.index(' for(int j=1;j<=n;j++)old'):]
Path('pure.cpp').write_text(t)
from evolve import prepare
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/forced';sim=tmp+'/pure'
 for src,fn in [('forced.cpp',exe),('pure.cpp',sim)]:sp.run(['c++','-O3','-std=c++17',src,'-o',fn],check=True)
 prepare(tmp,1.084)
 for line in Path('nodes.log').read_text().splitlines():
  if not line.startswith('wall'):continue
  N,R,h,wall,mu,w,*rest=map(float,line.split()[1:])
  row=sp.check_output([exe,*map(str,[N,R,h,w,1])],cwd=tmp).splitlines()[-1].decode()
  print(row,flush=True)
  if R!=480 or h!=.25:continue
  core=float(row.split()[3])
  for amp in (.020,.010,0.,-.020,.030):
   args=['breathe',N,5200,h,4800,.5,0,amp/core]
   raw=sp.check_output([sim,*map(str,args)],cwd=tmp)
   Path(f'P{amp}.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0))
