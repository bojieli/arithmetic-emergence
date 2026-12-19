  int style=int(v/10); double K=v-style*10;
  for(int j=0;j<N;j++)for(int i=0;i<m;i++){
   double w=(j-N/2)*h,U=w/c,A=exp(-.05*U*U),p=B*(i%5);
   int b=m==5?j%5:i/5;
   double f=sqrt(1.1+k*lambda),z=eps*q[b],Q,P;
   if(style==0){Q=1+z*cos(p);P=-z*f*sin(p)+K*.1*U;}
   else if(style==1){Q=K*U+z*cos(p);P=-sqrt(1.2)-z*f*sin(p);}
   else{double angle=-K*U;Q=cos(angle)+z*cos(p+angle);P=-sqrt(1.1)*sin(angle)-z*f*sin(p+angle);}
   X[j*m+i]=A*Q;Z0[j*m+i]=A*P;
  }
  for(int i=0;i<n;i++){
   int j=i/m,b=m==5?j%5:i/5%5,r=i%5,l=i-r;
   double u=X[i],lap=X[(i+m)%n]+X[(i+n-m)%n]+X[l+(r+b)%5]+X[l+(r+5-b)%5]-4*u;
   if(m==25)lap+=X[i-5*b+5*((b+1)%5)]+X[i-5*b+5*((b+4)%5)]-2*u;
   double acc=k*lap+g*(X[(i+5*m)%n]+X[(i+n-5*m)%n]-2*u)-u+a*u*log(max(1e-100,u*u));
   Z0[i]=u-dt*Z0[i]+.5*dt*dt*acc;
  }
