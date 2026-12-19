from pathlib import Path
s=Path('../../round675/open/cube.cu').read_text()
s=s.replace('#include <cuda_runtime.h>','''#ifndef CPU
#include <cuda_runtime.h>
#else
#define __constant__
#define __global__
#endif''')
s=s.replace(' int n=N+1,n2=n*n,D=n*n2,c=blockIdx.y,p=blockIdx.x*blockDim.x+threadIdx.x;', ''' int n=2*N+1,n2=n*n,D=n*n2;
#ifdef CPU
 for(int c=0;c<C;c++)for(int p=0;p<D;p++){
#else
 int c=blockIdx.y,p=blockIdx.x*blockDim.x+threadIdx.x;
#endif''')
s=s.replace(' double val[8]={};',' double val[24]={};')
s=s[:s.index('   if(p==N)return')]+'''   if(p==0)return 24*(f[m]-f[0]);
   if(p==2*N)return 24*(f[-m]-f[0]);
   if(p==1||p==2*N-1)return 12*(f[-m]+f[m]-2*f[0]);
   return 16*(f[m]+f[-m])-f[2*m]-f[-2*m]-30*f[0];
'''+s[s.index('  };\n  return ih'):]
s=s.replace('auto grad=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};','auto grad=[&](int s){return (8*(u[p+s]-u[p-s])+u[p-2*s]-u[p+2*s])/(12*h);};')
s=s.replace('grad(i,n2),gy=grad(j,n),gz=grad(k,1)','grad(n2),gy=grad(n),gz=grad(1)')
s=s.replace('      if(rr[p]<=100.)','''      double X=(i-N)*h,Y=(j-N)*h,Z=(k-N)*h;
      if(rr[p]<=100.)''')
s=s.replace('val[6]+=de*rr[p]*rr[p];','''val[6]+=de*rr[p]*rr[p];
       val[8]=de*X;val[9]=de*Y;val[10]=de*Z;
       val[11]=de*X*X;val[12]=de*Y*Y;val[13]=de*Z*Z;
       val[14]=de*X*Y;val[15]=de*X*Z;val[16]=de*Y*Z;
       double odd=.5*(x-u[D-1-p]);
       val[17]=wt[p]*odd*odd/C;val[18]=wt[p]*x*x/C;
       val[22]=de*X*Y*Z;
       ''')
s=s.replace('if(!p){','''val[19]=X*val[2];val[20]=Y*val[2];val[21]=Z*val[2];
      const int origin=(D-1)/2;
      if(p==origin){''').replace('if(p==int(round(100/h))*n2)','if(p==origin+int(round(100/h))*n2)')
s=s.replace(' if(read){\n  __shared__ double rows[8][8];','''#ifdef CPU
 if(read) for(int q=0;q<24;q++)out[q]+=val[q];
 }
#else
 if(read){
  __shared__ double rows[24][8];''').replace('q<8;q++','q<24;q++').replace('if(threadIdx.x<8)','if(threadIdx.x<24)')
s=s.replace('}\nint main','''#endif
}
int main''')
s=s.replace('if(argc<9)','if(argc!=11)').replace('int N=atoi(av[1]),n=N+1','int N=atoi(av[1]);if(N<5||N>125)return 3;int n=2*N+1')
s=s.replace('bool linear=argc>9&&atoi(av[9]);','int rotate=atoi(av[9]);double eps=atof(av[10]);')
s=s.replace('if(linear||C!=125||D>17000000)return 4;','if(C!=125||D>17000000)return 4;')
s=s.replace('double x=i*h,y=j*h,z=k*h,r=sqrt(x*x+y*y+z*z),e=x*x/pow(stretch,2)+y*y*pow(stretch,2)+z*z;', '''double x=(i-N)*h,y=(j-N)*h,z=(k-N)*h,r=sqrt(x*x+y*y+z*z);
  // R=Rz(.43) Ry(-.71) Rx(.28) applied to spatial coordinates.
  auto plane=[](double &u,double &v,double t){double q=u*cos(t)-v*sin(t);v=u*sin(t)+v*cos(t);u=q;};
  double a1=x,a2=y,a3=z;
  if(rotate){plane(a2,a3,.28);plane(a3,a1,-.71);plane(a1,a2,.43);}
  double e=a1*a1/pow(stretch,2)+a2*a2*pow(stretch,2)+a3*a3;''')
s=s.replace('(i&&i<N?2:1)*(j&&j<N?2:1)*(k&&k<N?2:1)*h*h*h','(i&&i<2*N?1.:.5)*(j&&j<2*N?1.:.5)*(k&&k<2*N?1.:.5)*h*h*h')
s=s.replace('double f1=exp(-e/(2*70.*70.)),','double f1=exp(-e/(2*70.*70.))+eps*(x-2*y+3*z)/(sqrt(14.)*35.)*exp(-r*r/(2*35.*35.)),')
s=s.replace('int nb=(i==N)+(j==N)+(k==N);','int nb=(i==0||i==2*N)+(j==0||j==2*N)+(k==0||k==2*N);')
s=s.replace('max({x,y,z})','max({abs(x),abs(y),abs(z)})')
s=s.replace(' double ih=1/(12*h*h);\n\n if(C!=125',' if(C!=125')
s=s.replace(' double *x,*y,*aux,*out;', ''' double *x,*y,*aux,*out;
#ifdef CPU
 for(int row=0;row<125;row++)copy(ids[row],ids[row]+5,edges[row]);
 vector<double> buf(7*D),output(24);aux=buf.data();out=output.data();x=a.data();y=b.data();
 int z=0;for(auto field:{&g,&wt,&rr,&ell,&mask,&inv,&lamb}){copy(field->begin(),field->end(),aux+D*z++);}
#else''')
s=s.replace('cudaMalloc(&out,64)','cudaMalloc(&out,24*sizeof(double))').replace(' int every=round(50/dt);','#endif\n int every=round(50/dt);')
s=s[:s.index('  if(it%every==0)')]+'''  bool read=it%every==0;
  double v[24]={};
#ifdef CPU
  if(read)step<true>(x,y,N,h,dt,it,aux,v);
  else step<false>(x,y,N,h,dt,it,aux,v);
#else
  if(read){
   CUDA(cudaMemset(out,0,sizeof(v)));
   step<true><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
   CUDA(cudaMemcpy(v,out,sizeof(v),cudaMemcpyDeviceToHost));
  }else step<false><<<blocks,256>>>(x,y,N,h,dt,it,aux,out);
#endif
  if(read){
   for(double q:v)if(!isfinite(q))return 5;
   auto f=[](double y){printf("%.13g ",y);};
   f(it*dt);f(v[0]);f(v[1]);f(v[2]);f(v[3]);f(v[4]);f(v[5]/max(v[6],1e-30));f(sqrt(max(0.,v[7]-v[3]*v[3])));
   double E=max(v[1],1e-30);
   for(int j=8;j<=16;j++)f(v[j]/E);
   f(v[17]/max(v[18],1e-30));
   for(int j=19;j<=21;j++)f(v[j]/max(v[2],1e-30));
   f(v[22]/E);f(v[23]);
   printf("%.7g\\n",chrono::duration<double>(chrono::steady_clock::now()-time0).count());fflush(stdout);
  }
  swap(x,y);
 }
#ifndef CPU
 CUDA(cudaDeviceSynchronize());
#endif
}
'''
s=s.replace('val[4]+=x/C;', 'val[4]+=x/C;\n      if(p==origin-int(round(100/h))*n2)val[23]+=x/C;').replace('atomicAdd(out+', 'if(z!=0)atomicAdd(out+')
Path('cube.cu').write_text(s)
