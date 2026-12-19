from evolve import *
s=Path('forced.cpp').read_text().replace('vector<X> rhs(n+1);','vector<X> rhs(n+1),dc(n+1),init=x;double ma=0;')
s=s.replace('  aux<<U[j]<<" "<<W[j]<<" "<<a<<" "<<c<<"\\n";','  dc[j]=rhs[j];dc[j].b=0.;dc[j].z+=b*b/(r*sq);ma+=h*(a*a+b*b);')
s=s.rsplit('}',1)[0]+r"""
 vector<X> harm=x;
 for(int j=1;j<n;j++){
  double r=h*j,phi=W[j]/r;
  B[j]=Mat{2*l-phi-mu,0,-sq*U[j]/r,3*l,0,(j==n-1?l:2*l)+5*beta*pow(phi,4)}.fac(B[j-1],l*l);
  x[j]=B[j]*(dc[j]+x[j-1]*l);
  y[j]=B[j]*(X{U[j],0,0}+y[j-1]*l);
 }
 double ux=0,uy=0;
 for(int j=n-1;j>=1;j--){
  x[j]=x[j]+B[j]*(x[j+1]*l);y[j]=y[j]+B[j]*(y[j+1]*l);
  ux+=U[j]*x[j].a.real()*h;uy+=U[j]*y[j].a.real()*h;
 }
 double dm=(-ma/4-ux)/uy;
 for(int j=1;j<n;j++){
  X v=x[j]+y[j]*dm+harm[j];
  aux<<U[j]<<" "<<W[j]<<" "<<real(init[j].a/scale)<<" "<<sq*real(init[j].z/scale)<<" "<<real(v.a)<<" "<<sq*real(v.z)<<"\n";
 }
}
"""
Path('correction.cpp').write_text(s)
t=Path('pure.cpp').read_text().replace('double U,W,a,c;aux>>U>>W>>a>>c;', 'double U,W,a,c,x,y;aux>>U>>W>>a>>c>>x>>y;a+=bc*delta*x;c+=bc*delta*y;').replace('next[n]=bc?', 'next[n]=false?')
Path('start.cpp').write_text(t)
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/correct';sim=tmp+'/start'
 for src,fn in [('correction.cpp',exe),('start.cpp',sim)]:sp.run(['c++','-O3','-std=c++17',src,'-o',fn],check=True)
 prepare(tmp,1.084)
 N=1.082602301510324
 row=sp.check_output([exe,*map(str,[N,480,.25,.0331050490833581,1])],cwd=tmp).splitlines()[-1].decode()
 print(row,flush=True)
 for a,bc in [(.01,1),(.005,1),(.005,0)]:
  args=['breathe',N,5200,.25,4800,.5,bc,a/float(row.split()[3])]
  raw=sp.check_output([sim,*map(str,args)],cwd=tmp)
  Path(f'Q{a}_{bc}.gz').write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+raw,mtime=0))
