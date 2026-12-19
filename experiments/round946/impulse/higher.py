from pathlib import Path
import numpy as np
s=Path('impulse.cpp').read_text()
s=s.replace('int main(int argc','''
void step9(Row& x,const V&s,int t){
 static V lo,hi;
 if(lo.empty()){
  lo.resize(L);hi.resize(L);
  for(int i=0;i<L;i++){
   double ratio=fmax(0.,(i-.5)/(i+.5));
   hi[i]=9/((i+.5)*(1-pow(ratio,9))*h*h);
   lo[i]=hi[i]*pow(ratio,8);
  }
 }
 for(int k=0;k<N;k++){
  auto p=x.f.data()+k*L,q=x.v.data()+k*L;
  for(int i=0;i<L-2;i++){
   double d=hi[i]*(p[i+1]-p[i])+lo[i]*(p[abs(i-1)]-p[i]);
   double a=d-s[k*L+i];
   q[i]=t?2*p[i]-q[i]+dt*dt*a:p[i]+dt*(q[i]+.5*dt*a);
  }
 }
 x.f.swap(x.v);
}
double plane3(double t,double r){
 if(t+r<=225||t-r>=375)return 0;
 // Rodrigues formula gives an integral of the third derivative, with compact support in mu
 const double x[]={NODES},w[]={WEIGHTS};
 double lo=r?max(-1.,(225-t)/r):-1.,hi=r?min(1.,(375-t)/r):1.,s=0;
 for(int k=0;k<5;k++){
  double mu=.5*(hi+lo+x[k]*(hi-lo)),q=1-mu*mu,u=(t+r*mu-225)/150;
  s+=w[k]*q*q*q*(1-6*u+6*u*u);
 }
 return -7./96*.5*(hi-lo)*60./(150.*150*150)*s;
}
int main(int argc''')
nodes,weights=np.polynomial.legendre.leggauss(5)
s=s.replace('NODES',','.join(map(str,nodes))).replace('WEIGHTS',','.join(map(str,weights)))
s=s.replace('Row F,P,Y;','Row F,P,Y,J;V q3(N*L),m3(N*L),i3(L);').replace('{&F,&P}','{&F,&P,&J}').replace('inc[i]=plane(n*dt,i*h);','{inc[i]=plane(n*dt,i*h);i3[i]=plane3(n*dt,i*h);}')
s=s.replace('v[j]=(1+x)*p;', 'double p3=J.f[j]+i3[i];q3[j]=(1+x)*p3;v[j]=(1+x)*p;').replace('+r*r*p*p/6.;','+r*r*p*p/6.+pow(r,6)*p3*p3/14.;').replace('graph(w,e);','graph(w,e);graph(q3,m3);')
s=s.replace('u[j]=.5*x*m[j];','double p3=J.f[j]+i3[i];q3[j]=.5*p3*m[j]+x*m3[j];u[j]=.5*x*m[j];').replace('+r*r*p*b[j]/3.;','+r*r*p*b[j]/3.+pow(r,6)*p3*m3[j]/7.;').replace('Y.step(w,n);','Y.step(w,n);step9(J,q3,n);')
Path('higher.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./impulse'","'./higher'").replace('A,B=z[:,:-65].reshape(T+1,2,65,nr)','A,B,J=z[:,:-65].reshape(T+1,3,65,nr)').replace('mode(A),mode(B)','mode(A),mode(B)+mode(J)*r[:nr,None]**2').replace("f'{tag}_","f'high/{tag}_")
Path('high.py').write_text(s)
