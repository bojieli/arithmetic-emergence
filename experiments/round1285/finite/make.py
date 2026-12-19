from pathlib import Path
s=Path('../../round1284/transverse/transverse.cu').read_text()
s=s[:s.index(' double r=h*(i/125)')]+''' double r=h*(i/125),u=x[i+b],X=1+u/r;
 double acc=B*(x[i+b-125]+x[i+b+125]-2*u)/(h*h);
 double a=0;
 int js[]={j,nx[j],px[j],ny[j],py[j]};
 for(int t=0;t<5;t++){
  double v=x[b+k+js[t]];
  a+=(t?1.:-4.)*v*(2+v/r);
 }
 p[i+b]+=d*(acc+X*a/16);
}
''' + s[s.index('int main('):]
s=s.replace('T=lround(3072*s*s)','T=lround(768*s*s)').replace('x[z+(c+1)*L]=G*dis[c][j];p[z+(c+1)*L]=G*vel[c][j];','''double eps=(c%2?-1.:1.)*(c<2?.01:.005);
    x[z+(c+1)*L]=x[z]+eps*G*dis[0][j];
    p[z+(c+1)*L]=p[z]+eps*G*vel[0][j];''').replace('if(i==n)continue;','')
s=s[:s.index('  if(t%lround(12/dt)')] + r'''  if(t%lround(.5/dt)==0){
   bool whole=t==0||t==lround(T/dt);
   int end=whole?n:lround(24/h)+1;
   for(int b=0;b<5;b++){
    int offset=b*L;
    size_t count=(end+1)*125*sizeof(double);
    CK(cudaMemcpy(x.data()+offset,a+offset,count,cudaMemcpyDeviceToHost));
    CK(cudaMemcpy(p.data()+offset,v+offset,count,cudaMemcpyDeviceToHost));
    double E=0,Q=0,I=0,C=0,proj[8]={};
    for(int i=1;i<end;i++){
     double r=i*h,z[125],P=0,D=0,K=0,J=0,U=0;
     for(int j=0;j<125;j++){
      int k=offset+125*i+j;
      z[j]=x[k]*(2+x[k]/r);
      double slope=(x[k+125]*i-x[k]*(i+1))/sqrt(i*(i+1.))/h;
      P+=p[k];D+=slope;K+=.5*p[k]*p[k];J+=.5*B*slope*slope;
      if(i==1){
       double w[]={r0[j%25],i0[j%25],r1[j%25],i1[j%25]};
       for(int m=0;m<4;m++){
        proj[m]+=x[k]*w[m]/(125*h);
        if(j<25)proj[4+m]+=x[k]*w[m]/(25*h);
       }
      }
     }
     for(int j=0;j<125;j++){
      int X=j/5%5,Y=j/25,Z=j%5;
      double dx=z[25*Y+5*((X+1)%5)+Z]-z[j],dy=z[25*((Y+1)%5)+5*X+(Z+X)%5]-z[j];
      U+=(dx*dx+dy*dy)/64;
     }
     double H=K+U-P*P/250,G=J-B*D*D/250;
     double w=clamp((24-r)/h+.5,0.,1.);
     E+=K+J+U;Q+=H+G;I+=w*H+(r<24?G:0);C+=w*(K+U)+(r<24?J:0);
    }
    printf("%.1f %d %.16g %.16g %.16g %.16g",t*dt,b,whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125);
    for(double u:proj)printf(" %.16g",u);
    puts("");
   }
  }
''' + s[s.index('  if(t==lround(T/dt))break;'):]
Path('finite.cu').write_text(s)
