from pathlib import Path
s=Path('../../round56/write/write.cu').read_text()
s=s[:s.index('int main(')]
s+='''
using namespace std;
__global__ void addpulse(Graph g,double* q,double W,int a,int b,int phase,int tick,int R){
 int idx=blockIdx.x*256+threadIdx.x;if(idx>=g.m*g.h*g.n*5)return;
 int x=idx/5%g.m, y=idx/(5*g.m)%g.h,w=idx/(5*g.m*g.h), z=idx%5;
 double X=.2*remainder(double(x),double(g.m)),Y=.2*remainder(double(y),double(g.h)),Z=.2*remainder(w-W,double(g.n)),r=X*X+Y*Y+Z*Z;
 if(r>R*R+1e-9)return;
 int angle=(tick==0?z-b*y:a*x+phase)%5;
 q[idx]+=.01*exp(-.05*r)*cos(TAU*angle/5);
}
__global__ void slice(Graph g,const double*q,double*dst){
 int idx=blockIdx.x*256+threadIdx.x;if(idx>=g.m*g.n)return;
 int x=idx%g.m,w=idx/g.m;double v=0;
 for(int z=0;z<5;z++)v+=q[g.id(x,0,w)+z]*cos(TAU*z/5);
 dst[idx]=v;
}
int main(int argc,char**argv){
 int m=atoi(argv[1]),n=m*2,h=m,R=atoi(argv[2]),L=m*h*n,N=L*5,nb=(L+255)/256;
 int times[]={3,7,27,52,102,122,182,242};
 double dt=.2,v=.35,c2=1.01,gamma=1/sqrt(1-v*v/c2);
 Graph g{m,h,n,0,dt,1};
 double *u,*p,*U,*P,*oscbuf,*plane;
 Moment*part;double2*weights;Center*centers;
 for(double** f:{&u,&p,&U,&P})CHECK(cudaMalloc(f,8ULL*N));
 CHECK(cudaMalloc(&part,sizeof(Moment)*nb));CHECK(cudaMalloc(&weights,sizeof(double2)*L));
 CHECK(cudaMalloc(&centers,sizeof(Center)*9));CHECK(cudaMalloc(&plane,8ULL*m*n*8));
 vector<double> amp(2*(m+n)+1);CHECK(cudaMalloc(&oscbuf,8*amp.size()));
 for(int j=0;j<2;j++){
  for(int k=-n/2;k<=n/2;k++)amp[k+m+n]=osc(gamma*(-j*.2-v*.2*k/c2));
  CHECK(cudaMemcpy(oscbuf,amp.data(),8*amp.size(),cudaMemcpyHostToDevice));
  init<<<nb,256>>>(g,oscbuf,j?p:u,0,v,0,-j*.2);
 }
 int pos=0;
 for(int t=-300;t<=242;t++){
  if(t==0){CHECK(cudaMemcpy(U,u,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(P,p,N*8ULL,cudaMemcpyDeviceToDevice));}
  if(t==0||(pos>0&&pos<=8&&times[pos-1]==t)){
   moments<<<nb,256>>>(g,u,p,weights,part,0);reduce_center<<<1,256>>>(g,part,nb,centers+pos);pos++;
  }
  update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);
 }
 Center cen[9];CHECK(cudaMemcpy(cen,centers,sizeof(cen),cudaMemcpyDeviceToHost));
 int K=m*n*8;vector<double> field(K),re(K),im(K);
 for(int blank=0;blank<2;blank++){
  vector<vector<double>> single(31,vector<double>(K));
  for(int j=-31;j<125;j++){
   int a=j>=0?j/25:(j>=-25?(j+25)/5:-1),b=j>=0?j/5%5:(j>=-30&&j<-25?j+30:-1),phase=j>=0?j%5:(j>=-25?(j+25)%5:0);
   if(blank){CHECK(cudaMemset(u,0,N*8ULL));CHECK(cudaMemset(p,0,N*8ULL));}
   else{CHECK(cudaMemcpy(u,U,N*8ULL,cudaMemcpyDeviceToDevice));CHECK(cudaMemcpy(p,P,N*8ULL,cudaMemcpyDeviceToDevice));}
   pos=0;
   for(int t=0;t<=242;t++){
    if((t==0&&b>=0)||(t==2&&a>=0))addpulse<<<(N+255)/256,256>>>(g,u,cen[0].w,a,b,phase,t,R);
    if(t==times[pos]){slice<<<(m*n+255)/256,256>>>(g,u,plane+pos*m*n);pos++;}
    if(t<242){update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);}
   }
   CHECK(cudaMemcpy(field.data(),plane,K*8ULL,cudaMemcpyDeviceToHost));
   if(j<0){single[j+31]=field;continue;}
   if(!phase){fill(re.begin(),re.end(),0.);fill(im.begin(),im.end(),0.);}
   for(int l=0;l<K;l++){
    double z=(field[l]-single[6+5*a+phase][l]-single[1+b][l]+single[0][l])*.2;
    re[l]+=z*cos(TAU*phase/5);im[l]-=z*sin(TAU*phase/5);
   }
   if(phase==4)for(int i=0;i<8;i++){
    double A=0,B=0,sum=0,D[3]={};
    for(int site=0;site<m*n;site++){
     int l=i*m*n+site;double x=.2*remainder(double(site%m),double(m)),w=site/m,v=re[l]*re[l]+im[l]*im[l];sum+=v;
     for(int r=0;r<3;r++){
      double dw=.2*remainder(w-((1-r)*cen[i+1].w+r*cen[0].w),double(n));
      if(x*x+dw*dw<=25){D[r]+=v;if(r==0){A+=re[l];B+=im[l];}}
     }
    }
    printf("%d %d %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g\\n",m,R,blank,a,b,times[i]-2,A,B,sum,D[0],D[1],D[2]);
    fflush(stdout);
   }
  }
 }
}
'''
Path('test.cu').write_text(s)
