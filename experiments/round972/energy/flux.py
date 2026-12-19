from pathlib import Path
s=Path('body.cpp').read_text()
s=s.replace('void moments(Row& F,Row& P,int*weights){','''void moments(Row& F,Row& P,int*weights,double t){
 // Add the incident wave analytically after finding the scattered field centered velocity.
 V b0(3*L),bp(3*L),bm(3*L);
 for(int i=0;i<=lround(68/h)+4;i++){
  b0[i]=plane(t,i*h);bp[i]=plane(t+dt,i*h);bm[i]=plane(t-dt,i*h);
 }
''').replace('double K=.5*','''  ut-=.25*dt*b0[i]*m[j];ut-=.5*dt*(1+x)*.125*(4*(1+x)-(4+F.f[idx[k][1]*L+i]+F.f[idx[k][2]*L+i]+F.f[idx[k][3]*L+i]+F.f[idx[k][4]*L+i]))*b0[i];
  ut+=.5*(bp[i]-bm[i])/dt;u+=b0[i];ur+=grad(b0.data(),i);
  double K=.5*''').replace('fwrite(out.data(),8,out.size(),stdout);','for(int i=0;i<nr;i++)fwrite(out.data()+i*9+6,8,1,stdout);').replace('if(n%lround(1./dt)==0&&n*dt>=445)','if(n%lround(.2/dt)==0&&n>0)').replace('moments(F,P,wt);','moments(F,P,wt,n*dt);')
Path('flux.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./body'","'./flux'").replace("reshape(T-444,-1,9)","reshape(5*T,-1)").replace("f'{tag}_","f'flux{tag}_")
Path('runflux.py').write_text(s)
