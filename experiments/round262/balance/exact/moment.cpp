    int W=center(z),L=-int(round(8/h));
    if(W>=L&&W<=detector&&tick>start){
     double mult=(y==0||y+1==Y?1.:2.);
     double wt=(W==L||W==detector?.5:1.)*mult*h;
     double s=m0*q[2],κ=(1+K)*a3;
     double D=(u[xr][0]-u[xl][0])/(2*h),E=(u[yr][0]-u[yl][0])/(2*h),H=(u[wr][0]-u[wl][0])/(2*h);
     auto sample=[&](int j,bool lap){
      int r=ir[j];double b=frac[j];
      if(lap)return m0*((1-b)*src.lap[r]+b*src.lap[r+1]);
      return m0*((1-b)*src.q[r][2]+b*src.q[r+1][2]);
     };
     for(int mode=0;mode<2;mode++){
      double alpha=mode?g*g:0.;
      auto add=[&](const Wave&q){return q[0]+alpha*(q[3]+q[4]+q[5]);};
      double X=(add(u[xr])-add(u[xl]))/(2*h);
      double Z=(add(u[wr])-add(u[wl]))/(2*h);
      double Yg=(add(u[yr])-add(u[yl]))/(2*h);
      double tau=(add(next)-add(p[i]))/(2*dt*c);
      int j=mode*15;
      if(W==detector){
       sums[j]+=mult*X*Z;
       sums[j+1]+=.5*mult*(sq(tau)+sq(Z)-sq(X)-sq(Yg));
      }
      if(W==L)sums[j+2]+=mult*X*Z;
      sums[j+3]+=wt*X*(add(p[i])-add(u[i]))/(dt*c2);
      sums[j+4]-=wt*X*(add(next)-add(u[i]))/(dt*c2);
      double coef=-alpha*wt/c2;
      sums[j+5]+=coef*X*f[5];
      sums[j+6]+=coef*X*f[3];
      sums[j+7]+=coef*X*f[4];
      sums[j+8]+=coef*(X-D)*f[5];
      if(W==L||W==detector)sums[j+9]+=alpha/c2*mult*2*κ*(W==L?-1.:1.)*s*D*H;
      sums[j+10]-=coef*κ*(sample(xr,false)-sample(xl,false))/(2*h)*(sq(D)+sq(E)+sq(H));
      sums[j+11]+=coef*κ*(sample(xr,true)-sample(xl,true))/(2*h)*sq(U);
     }
    }
