from pathlib import Path
s=Path('../../round1285/finite/finite.cu').read_text().replace('constexpr double B=.95;','constexpr double B=.95;\n__device__ __constant__ double coeff[4],spacing[4];')
s=s.replace(' double r=h*(i/125)',' h=spacing[blockIdx.y];\n double r=h*(i/125)').replace('double acc=B*','double acc=coeff[blockIdx.y]*')
s=s[:s.index(' double s=atof')] + ''' double speed=atof(argv[1]),h=atof(argv[2]),dt=atof(argv[3]),W=20,A=.0512,s=sqrt(speed/B);
 int ell=0,full=1,T=1200,n=ceil((sqrt(1.12)*T+125)/h),L=125*(n+1);
 double K[]={B,speed,speed,speed},H[]={h,h,h,h*s};
 CK(cudaMemcpyToSymbol(coeff,K,sizeof(K)));CK(cudaMemcpyToSymbol(spacing,H,sizeof(H)));
 vector<double>x(4*L),p(4*L);
''' +s[s.index(' mt19937_64'):]
s=s.replace('rng(atoi(argv[6]))','rng(atoi(argv[4]))')
s=s[:s.index(' for(int i=1;i<=n;i++){')]+''' for(int b=0;b<4;b++)for(int i=1;i<=n;i++){
  double r=i*H[b],rho=b==2?r/s:i*h;
  double F=A*exp(-.5*rho*rho/(W*W));
  double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(rho/W)/(4*B*rho);
  for(int j=0;j<125;j++){
   int z=b*L+i*125+j;
   x[z]=r*(phi+F*(r0[j%25]+r1[j%25]))+.01*r*F*dis[0][j];
   p[z]=r*F*(m0*i0[j%25]+m1*i1[j%25])+.01*r*F*vel[0][j];
  }
 }
''' +s[s.index(' double *a,*v;'):]
s=s.replace('dim3 grid((L+127)/128,5)','dim3 grid((L+127)/128,4)')
s=s[:s.index('   bool whole=')]+r'''   for(int b=0;b<4;b++){
    int offset=b*L+125;
    CK(cudaMemcpy(x.data()+offset,a+offset,125*sizeof(double),cudaMemcpyDeviceToHost));
    double row[4]={};
    for(int j=0;j<125;j++){
     double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
     for(int m=0;m<4;m++)row[m]+=x[offset+j]*w[m]/(125*H[b]);
    }
    if(fwrite(row,sizeof(double),4,stdout)!=4)return 2;
   }
  }
''' +s[s.index('  if(t==lround(T/dt))break;'):]
Path('width.cu').write_text(s)
