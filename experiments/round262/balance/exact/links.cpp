      if(mode){
       double div=0,bulk=0,edge=0;
       auto right=[&](int j){return j%n==n-1?j+1-n:j+1;};
       for(int l:{xl,xr,yl,yr,wl,wr}){
        double R=.5*(s+sample(l,false)),F=(u[l][0]-U)/h;
        double Rn=.5*(sample(xr,false)+sample(right(l),false)),Fn=(u[right(l)][0]-u[xr][0])/h;
        div+=R*F/h;
        bulk+=.25*(Rn-R)/h*F*Fn;
        if((l==wl||l==wr)&&(W==L||W==detector)){
         double Dl=(u[right(l)][0]-u[l%n==0?l+n-1:l-1][0])/(2*h);
         edge+=(W==L?-1.:1.)*(l==wr?1.:-1.)*.25*(D+Dl)*R*F;
        }
       }
       double common=2*alpha*kappa/c2;
       sums[j+9]+=common*mult*edge;
       sums[j+10]+=common*wt*bulk;
       sums[j+11]-=common*wt*.5*(sample(xr,true)-m0*lapB)/h*U*u[xr][0];
       sums[j+12]+=common*wt*D*(-f[5]/(2*kappa)-m0*U*lapB-div);
      }
