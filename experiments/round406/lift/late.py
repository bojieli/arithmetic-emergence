import numpy as np
s=open('inst.cpp').read().replace('300/h','1200/h').replace('200/dt','1000/dt')
i=s.index('   double sum=0;')
j=s.index('  }\n  for(int k=B;',i)
s=s[:i]+'''   double e=0,charge=0,asym=0,carrier=0;
   for(int i=1;i<=160;i++){
    double r=i*h,w=4*M_PI*h/375*(i==160?1:i%2?4:2);
    e+=w*r*r*V[i];
    for(int j=0;j<125;j++){
     int k=i*B+j;
     double b=((i>1?u[k-2*B]:-u[k])-u[k+2*B]+8*(u[k+B]-u[k-B]))/(12*h)-u[k]/r;
     e+=w*(b*b+v[k]*v[k])/2;
     double der=0,avg=0,other=0;
     for(int z=0;z<5;z++){
      double arg=2*M_PI*(j%5-z)/5;
      der+=u[k-j%5+z]*(sin(arg)+2*sin(2*arg))/5;
      avg+=u[k-j%5+z]/5;
      other+=u[i*B+(j%25)+z*25]/5;
     }
     charge+=w*der*v[k];carrier+=w*pow(u[k]-avg,2);asym+=w*pow(u[k]-other,2);
    }
   }
   printf("%g %.12g %.12g %.12g %.12g\\n",t*dt,e/E,charge,asym,carrier);
'''+s[j:]
open('late.cpp','w').write(s)
for l in ['1.2','1.5','1.6','1.7','1.8']:
 for eps in ['1e-05','1e-06']:
  a=np.fromfile('seed'+l+'_'+eps+'.bin');om,E=a[:2]
  q,p=a[2:].reshape(2,602,125)
  u=np.tile(-E/(4*np.pi*np.arange(302,1201,.5))[:,None],(1,125))
  q=np.vstack((q,-E/(4*np.pi*301)*np.ones((1,125)),-E/(4*np.pi*301.5)*np.ones((1,125)),u))
  assert len(q)==2402
  p=np.vstack((p,np.zeros((1800,125))))
  if eps=='1e-06':
   p[:602]=np.tile(p[:602].reshape(602,5,25).mean(1),(1,5))
   q[:602]=np.tile(q[:602].reshape(602,5,25).mean(1),(1,5))
   eps='control'
  np.r_[om,E,q.ravel(),p.ravel()].tofile('late'+l+'_'+eps+'.bin')
