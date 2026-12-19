constexpr int K=12;
struct Stats{double val[K];};
__global__ void pilotStats(double*u,double*v,Model m,double time,const int*dz,Stats*out){
    __shared__ double table[K][128];
    int l=blockIdx.x*blockDim.x+threadIdx.x;
    double data[K]={};
    if(l<m.N/P){
        int M=m.M,x[3]={l%M,l/M%M,l/M/M};
        double dist=0;for(int j=0;j<3;j++)dist+=sq(remainder(m.h*x[j]-time*m.v*(j==0),m.M*m.h));
        double mu=0,mv=0;
        for(int r=0;r<P;r++){mu+=u[l*P+r];mv+=v[l*P+r];}
        mu/=P;mv/=P;
        double ca[3]={},sa[3]={},cb[3]={},sb[3]={};
        for(int r=0;r<P;r++){
            int i=l*P+r;
            double a=u[i]-mu,b=v[i]-mv;
            data[0]+=a*a;data[1]+=b*b;
            int z[3]={r%5,r/5%5,r/25};
            for(int j=0;j<3;j++){
                double2 h=phase[z[j]];
                ca[j]+=a*h.x;sa[j]+=a*h.y;
                cb[j]+=b*h.x;sb[j]+=b*h.y;
            }
        }
        for(int j=0;j<3;j++){
            data[2]+=2*(sq(ca[j])+sq(sa[j]))/P;
            data[3]+=2*(sq(cb[j])+sq(sb[j]))/P;
            data[4]+=2*(ca[j]*sb[j]-sa[j]*cb[j])/P;
            data[9+j]=2*(sq(ca[j])+sq(sa[j])+sq(cb[j])+sq(sb[j]))/P;
        }
        data[5]=P*(mu*mu+mv*mv);
        data[6]=dist<=36?data[0]+data[1]:0;
        data[7]=(data[0]+data[1])*cos(5*B*x[0]/M);
        data[8]=(data[0]+data[1])*sin(5*B*x[0]/M);
    }
    for(int j=0;j<K;j++)table[j][threadIdx.x]=data[j];
    for(int d=64;d;d/=2){__syncthreads();if(threadIdx.x<d)for(int j=0;j<K;j++)table[j][threadIdx.x]+=table[j][threadIdx.x+d];}
    if(!threadIdx.x)for(int j=0;j<K;j++)out[blockIdx.x].val[j]=table[j][0]*m.h*m.h*m.h/P;
}
__global__ void energy(double*u,double*v,Model m,const int*dz,double*out){
   __shared__ double V[256];int t=threadIdx.x;double z=0;
   for(int j=blockIdx.x*blockDim.x+t;j<m.N;j+=blockDim.x*gridDim.x){
      double e=0;rhs(u,j,m,dz,e);z+=e+v[j]*v[j];
   }
   V[t]=z;
   for(int j=128;j;j/=2){__syncthreads();if(t<j)V[t]+=V[t+j];}
   if(!t)out[blockIdx.x]=V[0]*m.h*m.h*m.h/P;
}
void test(int key,double rate,double speed,double eps,double dt,double lambda,const int*dz){
 Model m{};m.r2=-1;m.h=.2;m.dual=1;m.K=.25;m.dt=.2;m.v=speed;
 m.M=150;m.axis=0;m.mix=1;m.c2=1.01;m.eps=eps;
 m.g=1/sqrt(1-m.v*m.v/m.c2);m.F=sqrt(1.3+m.K*lambda);
 int M=m.M,N=m.N=P*M*M*M,count=(M*M*M+127)/128,blocks=(N+255)/256;
 double *u,*v,*w,*Q,*scratch;Stats *rows;
 for(auto ptr:{&u,&v,&w})CK(cudaMalloc(ptr,8LL*N));
 CK(cudaMalloc(&scratch,2048*8));CK(cudaMalloc(&rows,count*sizeof(Stats)));CK(cudaMalloc(&Q,8*(4*M+1)));
 vector<Stats> buf(count);vector<double> oscbuf(4*M+1);
 for(int frame=0;frame<2;frame++){
    double t=-m.dt*frame;
    for(int k=-2*M;k<=2*M;k++)oscbuf[k+2*M]=osc(m.g*(t-m.v*m.h*k/m.c2));
    CK(cudaMemcpy(Q,oscbuf.data(),oscbuf.size()*8,cudaMemcpyHostToDevice));
    init<<<blocks,256>>>(frame?v:u,m,t,Q);
 }
 initvel<<<blocks,256>>>(u,v,m,dz);
 m.K=rate;m.dt=dt;
 int interval=lround(5/dt);
 for(int t=0;t<=24*interval;t++){
    if(t%interval==0){
       pilotStats<<<count,128>>>(u,v,m,t*m.dt,dz,rows);
       CK(cudaMemcpy(buf.data(),rows,count*sizeof(Stats),cudaMemcpyDeviceToHost));
       double sum[K]={};for(auto&r:buf)for(int j=0;j<K;j++)sum[j]+=r.val[j];
       energy<<<2048,256>>>(u,v,m,dz,scratch);
       double work[2048],E=0;CK(cudaMemcpy(work,scratch,sizeof(work),cudaMemcpyDeviceToHost));
       for(double x:work)E+=x;
       printf("%d %.17g %.17g %.17g %.17g %d %.17g",key,rate,speed,eps,dt,5*(t/interval),E);
       for(double x:sum)printf(" %.17g",x);
       printf("\n");
    }
    if(t==24*interval)break;
    kick<<<blocks,256>>>(u,v,w,m,dz,m.dt);swap(u,w);
    kick<<<blocks,256>>>(u,v,nullptr,m,dz,m.dt);
 }
 for(double*x:{u,v,w,Q,scratch})CK(cudaFree(x));
 CK(cudaFree(rows));fflush(stdout);
 fprintf(stderr,"done k=%.6g v=%.2g eps=%.2g dt=%.1g\n",rate,speed,eps,dt);
}
int mod(int a){return (a%5+5)%5;}
