#define main previous
#include "../../round858/memory/foldbase.cpp"
#undef main
double der(double *p,int i){return (8*(p[i+1]-p[abs(i-1)])-p[i+2]+p[abs(i-2)])/(12*h);}
int main(int argc,char **argv){
  L=atoi(argv[1]);h=atof(argv[2]);dt=atof(argv[3]);
  Row r,a,b,f;V m(N*L),sq(N*L);double wt[N];
  if(fread(idx,4,325,stdin)!=325||fread(wt,8,N,stdin)!=N)return 1;
  for(auto p:{&r.f,&r.v})if(fread(p->data(),8,N*L,stdin)!=N*L)return 2;
  for(int n=0;n<=lround(384/dt);n++){
    for(int s=0;s<4;s++){
      Row &x=s?a:r;
      for(int i=0;i<N*L;i++)sq[i]=x.f[i]*(2+x.f[i]);
      graph(sq,m);
      for(int k=0;k<N;k++){
        double *q=x.f.data()+k*L;
        for(int i=0;i<L-2;i++){
          int j=k*L+i;
          f.f[j]=x.v[j];
          f.v[j]=lap(q,i)-.5*(1+q[i])*m[j];
        }
      }
      if(!s&&n%lround(.25/dt)==0){
        // aperture with a smooth cosine taper.
        double out[9]={};
        for(int k=0;k<N;k++){
          double *q=x.f.data()+k*L,*v=x.v.data()+k*L;
          for(int i=1;i*h<=400;i++){
            int j=k*L+i;double R=i*h,t=min(1.,max(0.,(R-300)/100));
            double z=4*M_PI*h*wt[k]*R*R;
            double w=z*.5*(1+cos(M_PI*t)),d=z*.5*M_PI/100*sin(M_PI*t);
            double g=der(q,i),p=v[i],u=q[i],pot=sq[j]*m[j]/8;
            double T=.5*p*p,G=.5*g*g;
            out[0]+=w*(T+G+pot);
            out[1]+=w*.5*u*m[j]; // mean M=0
            out[2]+=w*(p*p+(g*g+R*(g*f.v[j]+p*der(v,i)))/3);
            out[3]+=d*R*(T+G-pot);
            out[4]+=d*u*g;
            out[5]-=w*(R*g+u)*p;
            out[6]+=d*g;
            out[7]-=d*u/R;
            out[8]+=d*p;
          }
        }
        fwrite(out,8,9,stdout);
      }
      for(int i=0;i<N*L;i++){
        double scale=(s==1||s==2)?2.:1.;
        double e=(s<2?.5:1)*dt;
        b.f[i]=(s?b.f[i]:0)+scale*f.f[i];
        b.v[i]=(s?b.v[i]:0)+scale*f.v[i];
        if(s<3){
           a.f[i]=r.f[i]+e*f.f[i];
           a.v[i]=r.v[i]+e*f.v[i];
        }else{
           r.f[i]+=dt/6*b.f[i];
           r.v[i]+=dt/6*b.v[i];
        }
      }
    }
  }
}
