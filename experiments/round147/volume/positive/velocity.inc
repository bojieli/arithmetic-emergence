// Synthesize all five cell components by three unnormalized inverse Fourier sums.
// Modes are stored in signed harmonic order. The last transform uses the W harmonics.
__global__ void transform_y(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*n*n)return;
 int y=a%m,i=a/m%n,w=a/(m*n);Z sum{};
 for(int j=0;j<n;j++)sum=sum+src[((w*n+i)*n+j)*5+y%5]*waves[j*m+y];
 dest[a]=sum;
}
__global__ void transform_x(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*m*n)return;
 int x=a%m,y=a/m%m,w=a/(m*m);Z sum{};
 for(int i=0;i<n;i++)sum=sum+src[(w*n+i)*m+y]*waves[i*m+x];
 dest[a]=sum;
}
__global__ void transform_w(int m,int n,const Z*src,const Z*waves,Z*dest){
 int a=blockIdx.x*256+threadIdx.x;
 if(a>=m*m*m)return;
 int w=a/(m*m),xy=a%(m*m);Z sum{};
 for(int j=0;j<n;j++)sum=sum+src[j*m*m+xy]*waves[j*m+w];
 dest[a]=sum;
}
void prepareMomentum(Config r,int M,int L,double c2,double amp,double s,double mu,double k,double shift,double sx0,double mx0,Z*workspace,Z*dest){
 using T=complex<double>;
 int n=2*M+1,m=r.m;
 vector<Z> waves(n*m),values(n*n*n*5);
 vector<T> X(n),A(n),modes(n*n*n*5);
 vector<double> q(n),disp(n);
 double e=r.e,h=r.h,K=r.k,H=r.H;
 double ratio=1+.04*(.2*log(84.79318771573914)-.8),g[4]={1,ratio,ratio,1};
 double n0=0,n1=0;
 for(int i=0;i<n;i++){
   double a=2*pi*(i-M)/L,b=h*a;
   q[i]=a;
   for(int j=0;j<m;j++){double z=b*(j<=m/2?j:j-m);waves[i*m+j]=Z{cos(z),sin(z)};}
   X[i]=polar(exp(-.25*pow(a/sx0,2)),30*hypot(mx0,sqrt(c2)*a));
   A[i]=polar(exp(-.25*pow((a-k)/s,2)),30*hypot(mu,sqrt(c2)*a)+shift*a);
   disp[i]=4*K*pow(sin(b/2),2)+4*H*pow(sin(2.5*b),2);
   n0+=abs(X[i]);n1+=abs(A[i]);
 }
 for(int i=0;i<n;i++){X[i]/=n0;A[i]*=amp/n1;}
 ifstream tab("cell.txt");
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int b=0;b<5;b++){
   double root,wt;tab>>root>>wt;
   T mode[5];for(auto&z:mode){double x,y;tab>>x>>y;z=T(x,y);}
   double l=disp[i]+disp[j]+K*(2*cos(h*q[i])+2*cos(h*q[j])-root);
   for(int w=0;w<n;w++){
      double f=h*(l+disp[w])/(e*e);
      double p=1,B=0,z=0,d=1;
      for(int v=0;v<4;v++){
        double t=f*g[v]*g[v],step=h/(g[v]*g[(v+1)%4]);
        z-=t*p;d-=t*B;
        p+=step*z;B+=step*d;
      }
      if(!(abs(.5*(p+d))<1&&B>0&&tab))exit(7);
      T rho=(polar(1.,-acos(.5*(p+d)))-p)/B-.5*f;
      T base=X[i]*X[j]*A[w]*rho;
      for(int y=0;y<5;y++)modes[((w*n+i)*n+j)*5+y]+=base*mode[y];
   }
 }
 for(int i=0;i<values.size();i++)values[i]=Z{modes[i].real(),modes[i].imag()};
 Z *a,*b,*c;
 OK(cudaMalloc(&a,sizeof(Z)*waves.size()));
 OK(cudaMalloc(&b,sizeof(Z)*values.size()));
 OK(cudaMalloc(&c,sizeof(Z)*m*n*n));
 OK(cudaMemcpy(a,waves.data(),sizeof(Z)*waves.size(),cudaMemcpyHostToDevice));
 OK(cudaMemcpy(b,values.data(),sizeof(Z)*values.size(),cudaMemcpyHostToDevice));
 transform_y<<<(m*n*n+255)/256,256>>>(m,n,b,a,c);
 transform_x<<<(m*m*n+255)/256,256>>>(m,n,c,a,workspace);
 transform_w<<<(m*m*m+255)/256,256>>>(m,n,workspace,a,dest);
 OK(cudaMemset(workspace,0,sizeof(Z)*m*m*m));
 OK(cudaFree(a));OK(cudaFree(b));OK(cudaFree(c));
}
