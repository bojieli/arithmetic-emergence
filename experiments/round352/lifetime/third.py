from evolve import *
s=Path('forced.cpp').read_text().rsplit('}',1)[0].replace('vector<X> rhs(n+1);','vector<X> rhs(n+1),init=x;')+r"""
 w*=1.5;
 double phi=W[n-1]/(R-h);
 Z ep=exp(Z(0,2)*asin(.5*h*sqrt(w+mu+phi)));
 Z em=exp(-2.*asinh(.5*h*sqrt(w-mu-phi)));
 for(int j=1;j<n;j++){
  double a=real(init[j].a/scale),b=real(init[j].b/scale),c=sq*real(init[j].z/scale),r=h*j;
  Z aa=x[j].a,bb=x[j].b,cc=sq*x[j].z;
  rhs[j]={(a*cc+aa*c)/(2*r),(b*cc+bb*c)/(2*r),((a*aa-b*bb)/r-beta*(10*pow(W[j],3)*c*cc+2.5*pow(W[j],2)*c*c*c)/pow(r,4))/sq};
 }
 for(int j=1;j<n;j++){
  double r=h*j,phi=W[j]/r,m=2*l-phi-mu;
  Z plus=(j==n-1?.5*l*(ep+em):Z(0)),off=(j==n-1?.5*l*(ep-em):Z(0));
  B[j]=Mat{m-plus,-w-off,-sq*U[j]/r,m-plus,0,2*l+5*beta*pow(phi,4)-w*w-(j==n-1?l*ratio(w):Z(0))}.fac(B[j-1],l*l);
  x[j]=B[j]*(rhs[j]+x[j-1]*l);
 }
 for(int j=n-1;j>=1;j--)x[j]=x[j]+B[j]*(x[j+1]*l);
 double pp=.5*abs(x[n-1].a+x[n-1].b)/pow(core,3);
 double v=sq*abs(w*x[n-1].z)/pow(core,3);
 double q=2*imag(ep)*pp*pp/h;
 cout<<N<<" "<<R<<" "<<h<<" "<<v<<" "<<pp<<" "<<q<<" "<<w.real()*q<<" "<<.5*v*v<<"\n";
}
"""
Path('third.cpp').write_text(s)
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/third';sp.run(['c++','-O3','-std=c++17','third.cpp','-o',exe],check=True)
 prepare(tmp,1.084)
 for line in Path('nodes.log').read_text().splitlines():
  if not line.startswith('wall'):continue
  N,R,h,wall,mu,w,*rest=map(float,line.split()[1:])
  print(sp.check_output([exe,*map(str,[N,R,h,w,1])],cwd=tmp).splitlines()[-1].decode(),flush=True)
