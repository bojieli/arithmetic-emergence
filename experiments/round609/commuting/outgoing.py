from pathlib import Path
s=Path('ultra.cpp').read_text().replace('constexpr int L=504','constexpr int L=1005').replace('void step(Field','void step(Field')
s=s.replace(' for(int m=0;m<=T;m++){',''' for(int m=0;m<=T;m++){
  double avg0=0,avg1=0,avg2=0;
  for(int a=0;a<5;a++){avg0+=U.x[a][N]/5;avg1+=U.x[a][N-1]/5;avg2+=U.x[a][N-2]/5;}
  double next=avg0-dt*(3*avg0-4*avg1+avg2)/(2*h);''')
s=s.replace('x[N+1]=x[N];','x[N+1]=x[N];')
s=s.replace('  if(m%int','''  if(m==0&&argc>6)for(int c=0;c<5;c++)for(int k=1;k<=N;k++){
    V.x[c][k]=U.p[c][k];V.p[c][k]=U.a[c][k];}
  if(!m||argc<=6){} 
  if(m%int''')
s=s.replace('V.x[c][i]=r*','V.x[c][i]=r*')
s=s.replace('  if(m==0&&argc>6)','  if(m==0&&argc>6)').replace('  if(!m||argc<=6){}','  if(!m&&argc>6){m--;argc=5;continue;}')
s=s.replace('  drift(U);drift(V);','''  if(m)for(int k=round(.6*N);k<=N;k++){
   double mean=0;for(int c=0;c<5;c++)mean+=U.p[c][k]/5;
   for(int c=0;c<5;c++)U.p[c][k]+=mean*(1/(damp[k]*damp[k])-1);}
  drift(U);drift(V);
  for(int c=0;c<5;c++){U.x[c][N]=next;U.p[c][N]=0;}''')
s=s.replace('cout<<m*dt','''double E=0,re=0,im=0,dre=0,dim=0;
   for(int c=0;c<5;c++){
    auto x=U.x[c],p=U.p[c];double co=cos(4*M_PI*c/5),si=sin(4*M_PI*c/5);
    re+=co*x[1];im+=si*x[1];dre+=co*p[1];dim+=si*p[1];
    for(int k=1;k<=round(100/h);k++){
     double grad=((k==1?-x[1]:x[k-2])-x[k+2]+8*(x[k+1]-x[k-1]))/(12*h)-x[k]*ir[k];
     E+=(.5*(grad*grad+p[k]*p[k])+.25*(x[k]+k*h)*(1+x[k]*ir[k])*(a0*g[c][k]+a1*(g[(c+1)%5][k]+g[(c+4)%5][k])+c2*s[k]))*h*4*M_PI/5;}}
   cout<<m*dt''').replace('<<vv*h/5<<"\\n";','<<vv*h/5<<" "<<E<<" "<<hypot(re,im)/h<<" "<<(re*dim-im*dre)/(re*re+im*im)<<"\\n";if(!isfinite(vv))break;')
Path('out.cpp').write_text(s)
