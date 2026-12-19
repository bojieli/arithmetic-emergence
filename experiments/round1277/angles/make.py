from pathlib import Path
s=Path('../../round1276/predict/predict.cu').read_text().replace('seed=atoi(argv[4])','seed=1,gap=atoi(argv[4])').replace('.75,1.5,.75,1.5','.625,1.25,.625,1.25').replace('int mode=3','int mode=gap')
s=s.replace(' for(int h=0;h<B;h++){',' double theta[24];\n for(int h=0;h<B;h++){\n  theta[h]=M_PI*((h%4)*.25+(h<8?0.:.0625));')
s=s.replace('if(j>1)for(int turn=0;turn<h%4;turn++){double tmp=re;re=-im;im=tmp;}','if(j>1){double tmp=re;re=tmp*cos(theta[h])-im*sin(theta[h]);im=tmp*sin(theta[h])+im*cos(theta[h]);}')
s=s[:s.index(' double stats')] + r'''
 double stats[24][4]={};
 for(int t=0;t<steps;t++){
  double y[24],M[2]={};
  for(int h=0;h<B;h++){
   y[h]=history[t*B+h]/init[h];
   if(!isfinite(y[h]))return 2;
   if(h<8)M[h/4]+=.25*y[h];
  }
  double G=(M[0]-64*M[1])/(1.-exp2(-6*gap)),F=M[0]-G;
  double C=.5*(y[0]-y[2]),S=.5*(y[1]-y[3]);
  for(int h=8;h<B;h++){
   double a=exp2(8-js[h/4]),b=weights[h/4],u=a*a*b*b*b*b,v=pow(a,2*gap+1)*b*b;
   double mean=F*u+G*a*v;
   double phase=(C*cos(2*theta[h])+S*sin(2*theta[h]))*v;
   double vals[]={y[h],y[h]-mean-phase,y[h]-mean-C*v,y[h]-64*M[1]*u-phase};
   for(int j=0;j<4;j++){
    if(!isfinite(vals[j]))return 3;
    stats[h][j]=fmax(stats[h][j],fabs(vals[j]));
   }
  }
 }
 for(int h=8;h<B;h++){
  printf("%d %.8g %d %d %.8g %d",N,dt,gap,js[h/4],weights[h/4],1+4*(h%4));
  for(double x:stats[h])printf(" %.17g",x);
  printf("\n");
 }
}
'''
Path('angles.cu').write_text(s)
