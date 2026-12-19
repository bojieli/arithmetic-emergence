from pathlib import Path
s=Path('../../round326/routes/routes.cu').read_text()
s=s.replace('int id,n,N,d=3','int law,id,n,N,d=3')
s=s.replace('    for(auto &v:r.wave)','    if(scanf("%d",&r.law)!=1)return 4;\n    for(auto &v:r.wave)')
s=s.replace('r.f0=r.on','r.blend=(r.law==1);\n   r.f0=r.on')
s=s.replace('M=0.,B=0.;','M=0.,B=0.,L2=0.;')
s=s.replace('M+=.5*w*e*e;', 'M+=.5*w*e*e;L2+=w*(v+basis_unused)*e;'.replace('basis_unused','s[k]'))
s=s.replace('   F[i]=r.gamma*(M*f*f*f+B)-v*y*y*y*y;','''   double lam=r.law==2?1.:r.law==3?0.:-37./3.;
   double force=r.law<=1?(M*f*f*f+B):(.75*lam*L2-3*(1.-lam)*M);
   F[i]=r.gamma*force-v*y*y*y*y;''')
Path('kernel.cu').write_text(s)
s=Path('../../round326/routes/predictor.cpp').read_text()
s=s.replace('double L,T,R[4]','double L,D,T,R[4]').replace('void set(int idx,int n,int N,Z initial','void set(int idx,int n,int N,int law,Z initial')
s=s.replace('T=1-L/(12*(1+K0));','T=1-L/(12*(1+K0));D=law==1?12*K*(.8*pow(sin(h),2)+.2*pow(sin(4*h),2)):L;')
s=s.replace('int P,id,n,N,drop;','int P,id,n,N,drop,law;')
s=s.replace('  for(auto &a:w)','  if(scanf("%d",&law)!=1)return 4;\n  for(auto &a:w)').replace('.set(idx[j],n,N,j<2?', '.set(idx[j],n,N,law,j<2?')
s=s.replace('      C[j]=(idx[j+2]==drop?0.:g)*x.T*y.T*z.T*(x.L+y.L+z.L)*(a[j]==b[j]?.5:1.);','''      double lam=law==2?1.:law==3?0.:-37./3.;
      double kernel=law<=1?x.D+y.D+z.D:1.5*lam*z.L-3*(1-lam)*(x.L+y.L-z.L);
      C[j]=(idx[j+2]==drop?0.:g)*x.T*y.T*z.T*kernel*(a[j]==b[j]?.5:1.);''')
s=s.replace('C[8]=-.5*g*u[10].T*pow(u[0].T,4)*(4*u[0].L-1.5*u[2].L-u[3].L+u[10].L);','C[8]=law<=1?-.5*g*u[10].T*pow(u[0].T,4)*(4*u[0].D-1.5*u[2].D-u[3].D+u[10].D):0.;')
s=s.replace('for(int j=5;j<11;j++)','for(int j=3;j<11;j++)')
Path('predictor.cpp').write_text(s)
