   if(n>170*d && n%(d/2)==0){
     U P(W);
     Z center{};
     // A translated axial coordinate system. Its unknown offset is applied only by the experimenter.
     R mass(W);array<long double,25> transverse{};
     for(int w=0;w<W;w++){
       int z=(w+offset)%W;
       for(int m=0;m<25;m++){
         Z pos=u[25*w+m].r;
         P[z]+=pos*conj(psi[m])/zeta;
         transverse[m]+=norm(pos);
         mass[z]+=norm(pos);
       }
       center+=mass[z]*polar(1.,tau*z/W);
     }
     double cen=arg(center)*W/tau;
     if(cen<0)cen+=W;
     int loc=lround(cen);
     printf("%.17g %.17g",n*h,cen);
     for(int rad:{1,2,4}){
       Z I{};double E=0;
       int width=5*d*rad;
       for(int j=-width;j<width;j++){
          int w=(loc+j+W)%W;
          double f=h*pow(cos(tau*j/(4.*width)),16)*norm(P[w]);
          E+=f;I+=f*root(-w);
       }
       printf(" %.17g %.17g %.17g",I.real(),I.imag(),E);
     }
     for(auto t:transverse)printf(" %.17g",double(t));
     puts("");
     if(save && (n==200*d||n==250*d)){
       // R alone. Store one full snapshot for independently checking the symmetry.
       char name[100];snprintf(name,sizeof(name),"%d-%d.bin",save,n/(5*d));
       auto f=fopen(name,"wb");
       for(auto &y:u)fwrite(&y.r,sizeof(Z),1,f);
       fclose(f);
     }
   }
