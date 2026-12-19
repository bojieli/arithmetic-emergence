#!/usr/bin/env python3
"""Patch R392 core.cu into flyby.cu.

Only `init` (two packets with a transverse offset) and `measure`/host output
(two tracked balls with a 2-D centre, transverse momentum density, field shells)
are touched.  step/lap/rows -- the dynamics -- are byte-identical to R392.
New command line arguments: argv[15]=impact parameter b (y offset of mover),
argv[16]=w0 (initial w of mover), argv[17]=srcA, argv[18]=movA.
With the defaults (srcA=0, movA=1, b=0, w0=0) the binary reproduces R392 exactly.
"""
from pathlib import Path
s = Path("core.cu").read_text()


def edit(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a))
    s = s.replace(a, b)


# ---- more statistics slots -------------------------------------------------
edit('constexpr int NS=64;', 'constexpr int NS=96;')

# ---- two packets in init ---------------------------------------------------
edit('__constant__ double dprof[9];',
     '__constant__ double dprof[9];\n__constant__ double imp,wini,srcA,movA;')
edit(''' double rr=sqrt(double(dx*dx+dy*dy+dw*dw)),m=dprof[0];
 double U=psi(rr,pr),s=(rr*100+1<int(dprof[8]))?psi(rr,pr+int(dprof[8])):-m*dprof[1]/(4*M_PI*rr);
 if(bc==2){double k=fmin(1.,fmax(0.,(rr-(N*.5-R))/R));s*=.5*(1+cos(M_PI*k));}
 double a=amp*U*sqrt(10/m)*dprof[3+x%5];
 double ang=dw*K;
 double qr=a*(cs[z]*cos(ang)-sn[z]*sin(ang)),qi=a*(sn[z]*cos(ang)+cs[z]*sin(ang));
 T t=seed*s+qr;''',
     ''' double m=dprof[0];
 double rr=sqrt(double(dx*dx+dy*dy+dw*dw));
 double dym=dy-imp,dwm=dw-wini;
 double rm=sqrt(double(dx*dx+dym*dym+dwm*dwm));
 double ss=(rr*100+1<int(dprof[8]))?psi(rr,pr+int(dprof[8])):-m*dprof[1]/(4*M_PI*rr);
 double sm=(rm*100+1<int(dprof[8]))?psi(rm,pr+int(dprof[8])):-m*dprof[1]/(4*M_PI*rm);
 double as=srcA*amp*psi(rr,pr)*sqrt(10/m)*dprof[3+x%5];
 double am=movA*amp*psi(rm,pr)*sqrt(10/m)*dprof[3+x%5];
 double ang=dwm*K;
 double qr=as*cs[z]+am*(cs[z]*cos(ang)-sn[z]*sin(ang));
 double qi=as*sn[z]+am*(sn[z]*cos(ang)+cs[z]*sin(ang));
 T t=seed*(srcA*srcA*ss+movA*movA*sm)+qr;''')

# ---- measure: 2-D ball centre ---------------------------------------------
edit('__global__ void measure(const T*q,const T*p,const T*pp,const T*en,const T*loss,'
     'const double*pr,Stat*buf,int N,int R,int first,int free_mode,int side,double center,double K){',
     '__global__ void measure(const T*q,const T*p,const T*pp,const T*en,const T*loss,'
     'const double*pr,Stat*buf,int N,int R,int first,int free_mode,int side,double center,'
     'double centerY,double K){')
edit('''   x=N/2+j/(side*side)-side/2;y=N/2+(j/side)%side-side/2;
   w=N/2+j%side-side/2+int(round(center));''',
     '''   x=N/2+j/(side*side)-side/2;y=N/2+(j/side)%side-side/2+int(round(centerY));
   w=N/2+j%side-side/2+int(round(center));''')
edit('  double delta=dw-center,r2=dx*dx+dy*dy+delta*delta,r=sqrt(r2);',
     '  double delta=dw-center,deltaY=dy-centerY;\n'
     '  double r2=side?dx*dx+deltaY*deltaY+delta*delta:dx*dx+dy*dy+delta*delta,r=sqrt(r2);')

# ---- measure: new global-mode field shells (slots 64..79) ------------------
edit('  a.u[28]=r<=2*R?ap*ap*.5:0;a.u[29]=r<=2*R?energy:0;',
     '''  a.u[28]=r<=2*R?ap*ap*.5:0;a.u[29]=r<=2*R?energy:0;
  if(!side){
   const double lo[8]={30,50,70,90,110,130,170,210};
   for(int sh=0;sh<8;sh++) if(r>=lo[sh]&&r<lo[sh]+20){a.u[64+2*sh]=av;a.u[65+2*sh]=1;}
  }''')

# ---- measure: new side-mode slots 40..58 -----------------------------------
edit('''   a.u[16]=r<=2*R?bc:0;
  }''',
     '''   a.u[16]=r<=2*R?bc:0;
   for(int j=0;j<2;j++){
      double L=j==0?2*R:1.5*R,taper=fmax(0.,1-r2/(L*L));
      a.u[40+j]=taper*taper*energy*deltaY;
   }
   double py=0,pw=0,px=0,pyf=0;
   int xm1=wrap(x-1,N),xp1=wrap(x+1,N),ym1=wrap(y-1,N),yp1=wrap(y+1,N);
   int wm1=wrap(w-1,N),wp1=wrap(w+1,N),tw=x%5;
   for(int z2=0;z2<5;z2++){
    int i2=idx(x,y,z2,w,N);
    double mom=(first?p[i2]:.5*(p[i2]+pp[i2]))*.2;
    pw+=-mom*(q[idx(x,y,z2,wp1,N)]-q[idx(x,y,z2,wm1,N)])*.5;
    px+=-mom*(q[idx(xp1,y,z2,w,N)]-q[idx(xm1,y,z2,w,N)])*.5;
    py+=-mom*(q[idx(x,yp1,wrap(z2+tw,5),w,N)]-q[idx(x,ym1,wrap(z2-tw,5),w,N)])*.5;
    pyf+=-mom*(q[idx(x,yp1,z2,w,N)]-q[idx(x,ym1,z2,w,N)])*.5;
   }
   a.u[42]=r<=2*R?py:0;a.u[43]=r<=2*R?pw:0;a.u[44]=r<=2*R?px:0;
   a.u[45]=r<=3*R?py:0;a.u[46]=r<=3*R?pw:0;a.u[47]=r<=3*R?px:0;
   a.u[48]=r<=2*R?pyf:0;a.u[49]=r<=3*R?energy:0;a.u[50]=r<=3*R?ac:0;
   double rp=sqrt(double(dx*dx+deltaY*deltaY)),ap2=fabs(delta);
   for(int l=51;l<=66;l++)a.u[l]=0;
   const double lo2[4]={25,35,45,55};
   if(ap2<=5){
    for(int sh=0;sh<4;sh++) if(rp>=lo2[sh]&&rp<lo2[sh]+10){a.u[51+2*sh]=av;a.u[52+2*sh]=1;}
   }
   if(rp<=5){
    for(int sh=0;sh<4;sh++) if(ap2>=lo2[sh]&&ap2<lo2[sh]+10){a.u[59+2*sh]=av;a.u[60+2*sh]=1;}
   }
  }''')

# ---- host: parameters ------------------------------------------------------
edit(''' CK(cudaMemcpyToSymbol(dprof,params,9*sizeof(double)));''',
     ''' CK(cudaMemcpyToSymbol(dprof,params,9*sizeof(double)));
 double h_imp=argc>15?atof(argv[15]):0,h_wini=argc>16?atof(argv[16]):0;
 double h_srcA=argc>17?atof(argv[17]):0,h_movA=argc>18?atof(argv[18]):1;
 CK(cudaMemcpyToSymbol(imp,&h_imp,8));CK(cudaMemcpyToSymbol(wini,&h_wini,8));
 CK(cudaMemcpyToSymbol(srcA,&h_srcA,8));CK(cudaMemcpyToSymbol(movA,&h_movA,8));''')
edit(' int limit=argc>12?atoi(argv[12]):0;',
     ' int limit=argc>12?atoi(argv[12]):0;\n'
     ' double trkMY=h_imp,trkMW=h_wini,trkSY=0,trkSW=0;')

# ---- host: two tracked bodies, 2-D centre iteration ------------------------
old_host = s[s.index('  if(sample){\n   CK(cudaGetLastError());'):
             s.index('  swap(p,pp);swap(q,qq);swap(v,vv);')]
new_host = '''  if(sample){
   CK(cudaGetLastError());
   measure<<<nb,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0,lin,0,0.,0.,0.);reduce<<<2048,64>>>(buf,nb,tmp);reduce<<<1,64>>>(tmp,2048,ans);
   Stat h;CK(cudaMemcpy(&h,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
   printf("%.10g",k*dt);for(double x:h.u){printf(" %.14g",x);if(!isfinite(x))return 3;}
   int side=6*R+3,n2=(side*side*side+127)/128;
   if(n2>nb)return 5;
   for(int body=0;body<2;body++){
    if((body==0&&h_movA==0)||(body==1&&h_srcA==0)){for(int l=0;l<2*(5+68);l++)printf(" 0");continue;}
    for(int window=0;window<2;window++){
     double ty=body?trkSY:trkMY,tw=body?trkSW:trkMW;
     Stat ex;int it;
     for(it=0;it<=24;it++){
      measure<<<n2,128>>>(q,p,pp,e,b,pr,buf,N,R,k==0,lin,side,tw,ty,atof(argv[13]));
      reduce<<<2048,64>>>(buf,n2,tmp);reduce<<<1,64>>>(tmp,2048,ans);
      CK(cudaMemcpy(&ex,ans,sizeof(Stat),cudaMemcpyDeviceToHost));CK(cudaDeviceSynchronize());
      double den=ex.u[17+2*window],sw2=ex.u[18+2*window]/den,sy2=ex.u[40+window]/den;
      if(!(den>0)||!isfinite(sw2)||!isfinite(sy2))return 8;
      if((fabs(sw2)<1.e-5&&fabs(sy2)<1.e-5)||it==24){
       printf(" %.14g %.14g %.14g %.14g %d",ty,tw,sy2,sw2,it);
       for(int l=0;l<68;l++)printf(" %.14g",ex.u[l]);
       break;
      }
      tw+=sw2;ty+=sy2;
     }
     if(window==0){if(body){trkSY=ty;trkSW=tw;}else{trkMY=ty;trkMW=tw;}}
    }
   }
   printf("\\n");fflush(stdout);
   if(limit&&time(nullptr)>begin+limit)return 4;
  }
'''
assert old_host in s
s = s.replace(old_host, new_host)

# ---- reduction must cover all NS slots (default launch used 64 threads) ----
edit('reduce<<<2048,64>>>(buf,nb,tmp);reduce<<<1,64>>>(tmp,2048,ans);',
     'reduce<<<2048,128>>>(buf,nb,tmp);reduce<<<1,128>>>(tmp,2048,ans);')
edit('reduce<<<2048,64>>>(buf,n2,tmp);reduce<<<1,64>>>(tmp,2048,ans);',
     'reduce<<<2048,128>>>(buf,n2,tmp);reduce<<<1,128>>>(tmp,2048,ans);')

Path('flyby.cu').write_text(s)
print('wrote flyby.cu', len(s))
