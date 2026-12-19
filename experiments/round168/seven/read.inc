   if(n>=26*7*d && n%4==0){
    R hker(1,1);
    for(int l=0;l<2*d;l++){
     R next(hker.size()+6);
     for(int j=0;j<int(hker.size());j++)for(int q=0;q<7;q++)next[j+q]+=hker[j]/7;
     hker.swap(next);
    }
    Z I[7]{},V1[7]{},F[7]{};double E=0;
    Sum Q,powTotal,inside,Qin,X;
    for(int w=0;w<W;w++){
     Z c{},f{};double m=0,rho=0;
     for(int x=0;x<49;x++){
      int i=w*49+x;
      c+=u[i].r*conj(psi[x])/zeta;
      f+=u[i].f/49.;m+=u[i].m/49.;
      rho+=imag(conj(u[i].r)*past[i].r)/h;
     }
     int l=w-W/2;
     Q.add(rho);powTotal.add(norm(c));X.add(rho*l*h);
     if(abs(l)<=4*7*d){inside.add(norm(c));Qin.add(rho);}
     if(abs(l)>6*d)continue;
     double weight=hker[l+6*d];
     E+=weight*norm(c);
     for(int r=0;r<7;r++){
      Z o=weight*root(-l*r);I[r]+=norm(c)*o;V1[r]+=m*o;F[r]+=f*o;
     }
    }
    printf("%.17g %.17g %.17g %.17g %.17g %.17g %.17g",n*h,peak,Q.v,X.v/Q.v,Qin.v/Q.v,inside.v/powTotal.v,E);
    for(int r=0;r<7;r++)for(Z v:{I[r]/E,V1[r],F[r]})printf(" %.17g %.17g",real(v),imag(v));
    puts("");
   }
