   if(n%(d/2)==0){
    U Rclock(W),Ffield(W);R rho(W),mu(W);
    Sum Q,M,neg,intensity;
    int imax=0;
    for(int w=0;w<W;w++){
     for(int m=0;m<25;m++){
      int i=w*25+m;
      Z pos=u[i].r;
      rho[w]+=n?imag(conj(pos)*past[i].r)/h:-imag(conj(pos)*past[i].r);
      Rclock[w]+=pos*conj(psi[m])/zeta;
      Ffield[w]+=u[i].f/25.;
      mu[w]+=u[i].m/25;
     }
     Q.add(rho[w]); M.add(rho[w]*(w-W/2)*h);neg.add(max(-rho[w],0.));
     intensity.add(norm(Rclock[w]));
     if(norm(Rclock[w])>norm(Rclock[imax]))imax=w;
    }
    double center=clock?M.v/Q.v/h+W/2:W/2;
    if(!clock)imax=W/2;
    int loc=lround(center),ip=int(floor(center));
    Z read=(ip+1-center)*Rclock[ip]+(center-ip)*Rclock[ip+1];
    double enclosed=0,share=0;
    for(int dw=-20*d;dw<=20*d;dw++){
     enclosed+=rho[loc+dw];share+=norm(Rclock[loc+dw]);
    }
    printf("%.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g",n*h,peak,Q.v,clock?neg.v/Q.v:0,clock?M.v/Q.v:0,(imax-W/2)*h,clock?enclosed/Q.v:0,clock?share/intensity.v:0,arg(read),abs(read));
    auto sample=[&](int center,int rad){
     Z low=0,high=0,mean=0;
     int n=5*d*rad;
     for(int j=-n;j<n;j++){
      int w=(center+j+W)%W;
      double win=pow(cos(tau*j/(4.*n)),16);
      Z oscill=win*root(-j);
      low+=win*Ffield[w];high+=oscill*Ffield[w];mean+=oscill*mu[w];
     }
     low*=.005/d;high*=.005/d;mean*=.01/d;
     for(Z v:{low,high,mean})printf(" %.17g %.17g",real(v),imag(v));
    };
    for(int site:{loc,imax,W/2})for(int rad:{1,2,4})sample(site,rad);
    // interior snapshots centered on prescribed coordinates for leakage checks
    if(n>=270*(d/2) && n<=295*(d/2))for(int j=-240;j<=240;j++){
     int w=W/2+j;
     printf(" %.12g %.12g %.12g",real(Ffield[w]),imag(Ffield[w]),mu[w]);
    }
    puts("");
   }
   if(n==170*d)break;
