from pathlib import Path
s=Path('null.cu').read_text()
s=s[:s.index(' u[i]=.5+')] + ''' u[i]=flag[i];p[i]=0.;
 for(int c=1;c<8;c++)u[c*N+i]=p[c*N+i]=0.;
}
struct Modes{double x[3],y[3];};
''' +s[s.index('__global__ void step'):]
s=s.replace('int N,double ref){','int N,double ref,double U,Modes a){')
s=s[:s.index('  double lg=')] + '''  double f=u[i],g=u[i+N],m1=-.2*f/U,m2=-.2*g/U+.1*f*f/(U*U);
  obs[0]=m2;
  for(int c=0;c<8;c++){
   int j=c*N+i;
   double b=u[j];
   double lap=(u[j+xm]-b)+(u[j+xp]-b)+(u[j+ym]-b)+(u[j+yp]-b)+(u[j+wm]-b)+(u[j+wp]-b);
   double src=c==1?.1*f*f/U:0.;
   if(c>=2){
     int k=(c-2)/2,t=20*k+i%20;
     double re=cc[t]*a.x[k]-ss[t]*a.y[k],im=ss[t]*a.x[k]+cc[t]*a.y[k];
     src=-m1*(c%2?im:re);
     if(c%2==0){
       double y=u[j+N];
       obs[1+5*k]=a.x[k];obs[2+5*k]=a.y[k];obs[3+5*k]=re*re+im*im;
       obs[4+5*k]=m2*a.x[k]+m1*(cc[t]*b+ss[t]*y);
       obs[5+5*k]=m2*a.y[k]+m1*(cc[t]*y-ss[t]*b);
     }
   }
   p[j]=2*b-p[j]+.04*(lap-ref*b+src);
  }
 }
''' +s[s.index(' for(int k=0;k<D;k++){'):]
s=s.replace('56ULL','64ULL').replace('for(double amp:{.15,.015,.0015,.00015,0.})','for(double amp:{1.})').replace('for(int b:{0,1})batch','for(int b:{1})batch')
s=s.replace('   double b=.5,z=.5;', '''   double b=.5,z=.5;
   Modes A{},P{};double ks[3]={M_PI/10,2*M_PI/5,4*M_PI/5};
   for(int j=0;j<3;j++){
       A.x[j]=1.;
       ks[j]=4*pow(sin(ks[j]/2),2);
       double phi=-2*asin(.1*sqrt(.8-.1*log(.25)+ks[j]));
       P.x[j]=cos(phi);P.y[j]=sin(phi);
   }''').replace('m,N,.8-.1*l);','''m,N,.8-.1*l,b,A);
      for(int j=0;j<3;j++){
         double h=2-.04*(ks[j]+.8-.1*l);
         P.x[j]=h*A.x[j]-P.x[j];P.y[j]=h*A.y[j]-P.y[j];
      }
      swap(A,P);''')
print(s)
