from pathlib import Path
s=Path('../../round1275/phase/phase.cu').read_text()
s=s.replace('double strength=atof(argv[5]);','double weights[]={1,1,.75,1.5,.75,1.5};').replace('8,9,10,11,12,13','8,11,8,9,10,11').replace('strength*1e-6','weights[h/4]*1e-6')
s=s[:s.index(' for(int h=0;h<B;h+=4)')] + r'''
 double stats[6][7]={};
 for(int t=0;t<steps;t++){
  double M[6],D[6],Y[6];
  for(int i=0;i<6;i++){
   int h=i*4;
   double *z=history.data()+t*B+h;
   for(int j=0;j<4;j++)if(!isfinite(z[j])||init[h+j]!=init[h])return 2;
   double even=z[0]+z[2],odd=z[1]+z[3];
   M[i]=.25*(even+odd)/init[h];D[i]=.25*(even-odd)/init[h];Y[i]=z[0]/init[h];
  }
  double G=(M[0]-64*M[1])/(1.-1./262144),F=M[0]-G;
  for(int i=0;i<6;i++){
   double a=exp2(8-js[i]),b=weights[i],u=a*a*b*b*b*b;
   double mean=F*u+G*pow(a,8)*b*b;
   double full=mean+D[0]*pow(a,7)*b*b;
   double vals[]={M[i],D[i],Y[i],M[i]-64*M[1]*u,M[i]-mean,Y[i]-full,D[i]-D[0]*pow(a,7)*b*b};
   for(int j=0;j<7;j++){
    if(!isfinite(vals[j]))return 3;
    stats[i][j]=fmax(stats[i][j],fabs(vals[j]));
   }
  }
 }
 for(int i=0;i<6;i++){
  printf("%d %.8g %d %d %.8g",N,dt,seed,js[i],weights[i]);
  for(double x:stats[i])printf(" %.17g",x);
  printf("\n");
 }
}
'''
Path('predict.cu').write_text(s)
