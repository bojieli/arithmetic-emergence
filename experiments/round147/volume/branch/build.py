from pathlib import Path
source=Path('../free.cpp').read_text()
a=source.index('      Z f=A[a]')
b=source.index('          line[idx',a)
s=source[:a]+'''      assert(space%4==0);
      double a1=1.,b1=0.,c1=0.,d1=1.;
      for(int n=0;n<4;n++){
         double kick=2*t*u[n]*u[n],move=h/(u[n]*u[(n+1)%4]);
         c1-=kick*a1;d1-=kick*b1;
         a1+=move*c1;b1+=move*d1;
      }
      double cos0=.5*(a1+d1);assert(abs(cos0)<1&&b1>0);
      Z eig(cos0,-sqrt(1-cos0*cos0)),rho=(eig-a1)/b1-t;
      assert(abs(c1+d1*(rho+t)-eig*(rho+t))<1.e-10);
      Z f=A[a],s=pow(eig,space/4);
      for(int idx=0;idx<T;idx++){
          Z p=f*rho;
'''+source[b:]
a=s.index('lastP[idx]=p;')+len('lastP[idx]=p;')
b=s.index('   for(int j=0;j<T;j++)for(int a=0;',a)
s=s[:a]+'''          f*=s;
        }
      }
    }
'''+s[b:]
Path('plus.cpp').write_text(s)
source=Path('../ball.cpp').read_text()
source=source.replace('U=power(U,N/4);','''double trace=.5*(U.a+U.d);
        Z ev=polar(1.,-acos(trace));
        Z initial=(ev-U.a)/U.b;
        U=power(U,N/4);''').replace('v0=Z(.5*kick,-alpha)*init','v0=initial*init').replace('Zf.p-=.5*kick*Zf.u;', '''Zf.p-=.5*kick*Zf.u;
        assert(abs(Zf.u-pow(ev,N/4)*init)<1.e-10*abs(init));''')
Path('sphere.cpp').write_text(source)
