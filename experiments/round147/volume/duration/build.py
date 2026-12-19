from pathlib import Path
init=''' vector<Z> radial(M*M+1);
 for(auto& val:radial){double x,y;cin>>x>>y;val=Z(x,y);}
 auto launch=[&](int i,int j,int a){int x=i-M,y=j-M,z=a-M,r=x*x+y*y+z*z;return r>M*M?Z{}:radial[r];};
'''
t=Path('../branch/sphere.cpp').read_text().replace('N=150*d;assert(N%4==0&&2*M<d*L);','N=steps;assert(2*M<d*L);')
t=t.replace(' int rad=20*d',init+' int rad=20*d')
t=t.replace('Z init=X[i]*X[j]*A[a],','Z init=launch(i,j,a),')
t=t.replace('U=power(U,N/4);','''U=power(U,N/4);
        for(int s=0;s<N%4;s++){
          double x=kick*u[s]*u[s],y=h/(u[s]*u[(s+1)%4]);
          U=mult({1-x*y,y,-x,1},U);
        }''')
t=t.replace('Zf.p-=.5*kick*Zf.u;', 'Zf.p-=.5*kick*u[N%4]*u[N%4]*Zf.u;')
t=t.replace('assert(abs(Zf.u-pow(ev,N/4)*init)<1.e-10*abs(init));','if(N%4==0)assert(abs(Zf.u-pow(ev,N/4)*init)<=1.e-10*abs(init));')
Path('sphere.cpp').write_text(t)
t=Path('../free.cpp').read_text().replace('  vector<Z> line',init+'  vector<Z> line')
t=t.replace('Z coef=X[i]*X[j]*Z(re,im);','Z coef=Z(re,im);').replace('double raw=norm(X[i]*X[j])*weight*chi2;', 'double raw=weight*chi2;')
t=t.replace('Z f=A[a],v=f*Z(t,-alpha);','''double a1=1.,b1=0.,c1=0.,d1=1.;
      for(int n=0;n<4;n++){
         double kick=2*t*u[n]*u[n],move=h/(u[n]*u[(n+1)%4]);
         c1-=kick*a1;d1-=kick*b1;
         a1+=move*c1;b1+=move*d1;
      }
      double cos0=.5*(a1+d1);assert(abs(cos0)<1&&b1>0);
      Z eig(cos0,-sqrt(1-cos0*cos0)),rho=(eig-a1)/b1;
      Z f=launch(i,j,a),v=f*rho;''')
Path('free.cpp').write_text(t)
