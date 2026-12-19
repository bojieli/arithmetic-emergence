    R mass(W/2+1);
    U tone(W/2+1);
    double seam=0,origin=0,maxarea=0;
    for(int i=0;i<W;i++){
     int r=abs(i-loc);r=min(r,W-r);
     double v=h*norm(Rclock[i]);
     mass[r]+=v;
     tone[r]+=v*light[i];
     if(i<160||i>=W-160)seam+=v;
     if(abs(i-W/2)<=160)origin+=v;
     int l=abs(i-imax);if(min(l,W-l)<=160)maxarea+=v;
    }
    for(int i=1;i<=W/2;i++){mass[i]+=mass[i-1];tone[i]+=tone[i-1];}
    auto partial=[&](int d0){
     double v=0;Z z=0;
     for(int l=-80;l<=80;l++){
      int m=d0+l;
      if(m<0)continue;
      m=min(m,W/2);
      v+=kern[l+80]*mass[m];z+=kern[l+80]*tone[m];
     }
     return make_pair(v,z);
    };
    int lo=0,hi=W/2;
    while(lo<hi){int m=(lo+hi)/2;if(partial(m).first<.5*mass.back())lo=m+1;else hi=m;}
    auto [m0,z0]=partial(lo);
    double pow=mass.back();
    printf(" %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",pow,seam/pow,origin/pow,maxarea/pow,h*lo,m0,real(z0),imag(z0),pow-m0,real(tone.back()-z0),imag(tone.back()-z0),norm(Rclock[loc])/norm(Rclock[imax]));
    for(int rad:{1,2,4}){
     Z z=0;double weight=0;
     for(int j=-40*rad;j<40*rad;j++){
      int i=(imax+j+W)%W;
      double v=h*norm(Rclock[i])*std::pow(cos(tau*j/(160.*rad)),16);
      z+=v*light[i];weight+=v;
     }
     printf(" %.17g %.17g %.17g",weight,real(z),imag(z));
    }
