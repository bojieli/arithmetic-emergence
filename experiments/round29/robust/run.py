"""Propagate an orthonormal real low-mode basis and diagonalize its Gram matrix."""
from pathlib import Path
import tempfile, subprocess, json, math
from concurrent.futures import ThreadPoolExecutor
# Integrator, background and FFT use the same convention as round28/causal.
source=r"""
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
#include <iostream>
#include <iomanip>
using namespace std;
using Z=complex<double>;
const Z I(0,1);
const double tau=6.2831853071795864769,O=sqrt(1.2);
template<int N> struct FFT{
 Z root[N];
 int rev[N];
 FFT(){
  for(int j=0;j<N;j++){
   root[j]=polar(1.,-tau*j/N);
   int b=0;for(int k=1;k<N;k*=2)b=b*2+!!(j&k);
   rev[j]=b;
  }
 }
 void rows(Z*x){
  for(int j=0;j<N;j++,x+=N){
   for(int k=0;k<N;k++)if(k<rev[k])swap(x[k],x[rev[k]]);
   for(int r=1;r<N;r*=2)
    for(int a=0;a<N;a+=2*r)
     for(int k=0;k<r;k++){
      Z u=x[a+k],v=root[k*N/(2*r)]*x[a+r+k];
      x[a+k]=u+v;x[a+r+k]=u-v;
     }
  }
 }
 void forward(Z*x){
  rows(x);
  for(int j=0;j<N;j++)for(int k=0;k<j;k++)swap(x[j*N+k],x[k*N+j]);
  rows(x);
 }
 void back(Z*x){
  for(int i=0;i<N*N;i++)x[i]=conj(x[i]);
  forward(x);
  for(int i=0;i<N*N;i++)x[i]=conj(x[i])/double(N*N);
 }
};
#include <fstream>
#include <string>
const double h=.6295882304218697,q=.8651534144943511;
double sq(double a){return a*a;}
template<int N> void evolve(int d,double e,int L,int idx,int T,string path){
 const int M=N*N;
 FFT<N> fft;
 vector<Z> u(M,1),v(M,I*O),w(M,0),p(M,0),a(M),b(M);
 vector<double> D(M);
 ofstream stream(path,ios::binary);
 int cols[11][3]={{0,0,0},{1,0,0},{1,0,1},{0,1,0},{0,1,1},{1,1,0},{1,1,1},{1,-1,0},{1,-1,1},{2,2,0},{2,2,1}};
 for(int i=0;i<M;i++){
  int j=i/N,s=i%N;
  D[i]=sq(h*min(j,N-j))+sq(q*min(s,N-s));
  auto seed=[&](int r,int m,int l,double e,Z &z,Z &t){
   double k=sq(h*r)+sq(q*m)+.2*l,f=sqrt(k+2.3-sqrt(5.29+4.8*k)),g=.1/(k-f*f+2*O*f-.1);
   Z a=polar(1.,tau*(r*s+m*j)/N);
   z+=e*(a+g*conj(a));
   t+=I*e*((O+f)*a+(O-f)*g*conj(a));
  };
  seed(1,1,0,e,u[i],v[i]);seed(3,-1,0,e,u[i],v[i]);seed(2,3,0,e,u[i],v[i]);
  if(idx>=0){
   auto m=cols[idx/4];
   double theta=tau*(m[0]*s+m[1]*j)/N;
   double ph=idx<4?1.:sqrt(2.)*(m[2]?sin(theta):cos(theta));
   double D0=sq(m[0]*h)+sq(m[1]*q)+.2*L;
   if(idx%4<2)w[i]=(idx%4?I:Z(1))*ph/sqrt(D0-(idx%4?0.:.2));
   p[i]=I*O*w[i]+(idx%4<2?Z(0):(idx%4==2?Z(1):I)*ph);
  }
 }
 auto step=[&](double t){
  for(int i=0;i<M;i++){
   a[i]=u[i]+=.5*t*v[i];b[i]=w[i]+=.5*t*p[i];
  }
  fft.forward(a.data());fft.forward(b.data());
  for(int i=0;i<M;i++){a[i]*=-D[i];b[i]*=-D[i]-.2*L;}
  fft.back(a.data());fft.back(b.data());
  for(int i=0;i<M;i++){
   double rho=norm(u[i]),f=.1*log(rho)-1.2;
   v[i]+=t*(a[i]+f*u[i]);
   p[i]+=t*(b[i]+f*w[i]+(.2/rho)*real(conj(u[i])*w[i])*u[i]);
   u[i]+=t*.5*v[i];w[i]+=t*.5*p[i];
  }
 };
 double c=1/(2-cbrt(2.));
 for(int l=0;l<=T*d;l++){
  if(l%(40*d)==0){
   Z mean=0;
   for(auto x:u)mean+=x;
   Z phase=conj(mean)/abs(mean);
   const auto &x=idx<0?u:w,&y=idx<0?v:p;
   a=x;fft.forward(a.data());
   vector<double> row;
   row.reserve(5*M);
   for(int i=0;i<M;i++){
    Z grad=a[i]*(sqrt(D[i]+.2*(L-1))/N);
    Z vel=y[i]-I*O*x[i];
    row.insert(row.end(),{real(grad),imag(grad),real(vel),imag(vel),sqrt(.2)*imag(phase*x[i])});
   }
   row.push_back(L==1?sqrt(.2/M)*real(phase*a[0]):0.);
   stream.write((char*)row.data(),row.size()*sizeof(double));
  }
  if(l==T*d)break;
  step(c/d);step((1-2*c)/d);step(c/d);
 }
}
double dot(const vector<double>&a,const vector<double>&b){
 double s=0;for(size_t i=0;i<a.size();i++)s+=a[i]*b[i];return s;
}
int main(int argc,char**argv){
 int N=atoi(argv[1]),d=atoi(argv[2]),L=atoi(argv[3]),idx=atoi(argv[4]),T=atoi(argv[5]);
 double e=atof(argv[6]);string path=argv[7];
 if(idx>=-1){
  if(N==16)evolve<16>(d,e,L,idx,T,path);
  else evolve<32>(d,e,L,idx,T,path);
  return 0;
 }
 int k=L==1?40:44;
 vector<ifstream> files;
 for(int i=0;i<=k;i++)files.emplace_back(path+to_string(i==k?-1:(44-k+i)),ios::binary);
 vector<vector<double>> data(k+1,vector<double>(5*N*N+1));
 cout<<setprecision(16);
 for(int t=0;t<=T;t+=40){
  for(int i=0;i<=k;i++)if(!files[i].read((char*)data[i].data(),data[i].size()*sizeof(double)))return 2;
  for(int i=0;i<=k;i++)for(int j=i;j<=k;j++)cout<<dot(data[i],data[j])/(N*N)<<" ";
  cout<<"\n";
 }
}
"""
def eig(a):
    n=len(a)
    scale=0
    for _ in range(60):
        scale=max(abs(a[i][j]) for i in range(n) for j in range(i))
        if scale<1e-12:break
        for i in range(n):
            for j in range(i):
                if abs(a[i][j])<1e-14:continue
                x=(a[i][i]-a[j][j])/(2*a[i][j])
                t=math.copysign(1,x)/(abs(x)+math.hypot(x,1))
                c=1/math.sqrt(1+t*t);s=t*c
                a[i][i]+=t*a[i][j]
                a[j][j]-=t*a[i][j]
                a[i][j]=a[j][i]=0
                for r in range(n):
                    if r==i or r==j:continue
                    l,m=a[i][r],a[j][r]
                    a[i][r]=a[r][i]=c*l+s*m
                    a[j][r]=a[r][j]=-s*l+c*m
    assert scale<1e-11
    return sorted(math.sqrt(max(0,a[i][i])) for i in range(n))
def process(cfg,folder,exe,pool):
    N,d,L,T,e=cfg
    first=4 if L==1 else 0
    prefix=str(folder/'mode')
    def call(idx):
        args=[N,d,L,idx,T,e,prefix+str(idx) if idx!=-2 else prefix]
        return subprocess.check_output([exe,*map(str,args)],text=True)
    list(pool.map(call,[-1,*range(first,44)]))
    rows=[]
    m=44-first
    for i,line in enumerate(call(-2).splitlines()):
        values=iter(map(float,line.split()))
        a=[[0.]*(m+1) for _ in range(m+1)]
        for r in range(m+1):
            for j in range(r,m+1):a[r][j]=a[j][r]=next(values)
        b=[x[:-1] for x in a[:-1]]
        if i==0:assert max(abs(b[j][k]-(j==k)) for j in range(m) for k in range(m))<1.e-10
        raw=eig([x[:] for x in b])[-1] if L==1 else None
        if L==1:
            for j in range(m):
                for k in range(m):b[j][k]-=a[j][m]*a[k][m]/a[m][m]
        sv=eig(b)
        rows.append(dict(time=i*40,top=sv[-1],minimum=sv[0],raw=raw,singular=sv))
    assert rows[-1]['time']==T
    peak=max(rows,key=lambda x:x['top'])
    print(cfg,peak['time'],peak['top'],rows[-1]['top'],rows[-1]['raw'],flush=True)
    return dict(config=cfg,peak_time=peak['time'],peak=peak['top'],trace=rows)
def main():
    with tempfile.TemporaryDirectory() as td,ThreadPoolExecutor(max_workers=10) as pool:
        folder=Path(td);exe=str(folder/'test')
        subprocess.run(['c++','-std=c++17','-O3','-ffast-math','-x','c++','-','-o',exe],input=source,text=True,check=True)
        rows=[]
        for cfg in [[16,32,L,1280,.03] for L in [4,1,2,3,5]]+[[16,32,4,1280,0],[16,64,4,1280,.03],[32,32,4,1280,.03],[16,64,2,1280,.03],[32,32,2,1280,.03]]:
            rows.append(process(cfg,folder,exe,pool))
            Path('results.json').write_text(json.dumps(rows,indent=1)+'\n')
if __name__=='__main__':main()
