from pathlib import Path
s=Path('channel.cu').read_text()
s=s.replace('__global__ void init','__device__ double Fpt(double);\n__global__ void init').replace('amp*U*sqrt','U*sqrt')
a=s.index(' T t=seed*s+')
b=s.index(' b[i]=0;',a)
s=s[:a]+''' double theta=amp*rr*rr/(2*R*R);
 if(amp==99){
  unsigned t=(unsigned)x*0x9e3779b9u^(unsigned)y*0x7f4a7c15u^(unsigned)w*0xf39cc061u;
  t=(t^(t>>16))*0x7feb352du;t=(t^(t>>15))*0x846ca68bu;t^=t>>16;
  theta=(2*M_PI/5)*(t%5);
 }
 double h=cos(theta),k=sin(theta),A=0,B=0;
 if(a!=0&&!free_mode){
  for(int l=0;l<5;l++){
   double c=cs[l]*h-sn[l]*k;
   A+=cs[l]*Fpt(a*cs[l]);
   B+=c*Fpt(a*c);
  }
 }
 double D=(B==0)?1.:A/B;
 T t=a*(cs[z]*h-sn[z]*k);
 q[i]=qq[i]=t;p[i]=m*a*D*(cs[z]*k+sn[z]*h);v[i]=vv[i]=free_mode?T(1):V(t);
''' +s[b:]
Path('chirp.cu').write_text(s)
