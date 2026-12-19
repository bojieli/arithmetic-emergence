from pathlib import Path
s=Path('../../round1285/finite/finite.cu').read_text().replace('double eps=(c%2?-1.:1.)*(c<2?.01:.005);','double eps=c==0?.001:c==1?.003:c==2?.01:.03;')
s=s.replace('int main(int argc',r'''__constant__ double cs[10],sn[10];
__global__ void charge(const double*x,const double*p,double*out,int n,int L){
 __shared__ double u[256];
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 double sum=0;
 if(i<(n-1)*25){
  int k=125+5*i+L*blockIdx.y;
  for(int m=0;m<2;m++){
   double ur=0,ui=0,pr=0,pi=0;
   for(int z=0;z<5;z++){
    int j=5*m+z;
    ur+=cs[j]*x[k+z];ui+=sn[j]*x[k+z];
    pr+=cs[j]*p[k+z];pi+=sn[j]*p[k+z];
   }
   sum+=(m+1)*(ui*pr-ur*pi);
  }
 }
 int j=threadIdx.x;u[j]=sum;__syncthreads();
 for(int d=128;d;d/=2){if(j<d)u[j]+=u[j+d];__syncthreads();}
 if(!j)out[blockIdx.y*gridDim.x+blockIdx.x]=u[0];
}
int main(int argc''')
s=s.replace(' double f=1/(2-cbrt',r''' int blocks=((n-1)*25+255)/256;
 double C[10],S[10],*sum;
 for(int m=0;m<2;m++)for(int z=0;z<5;z++){
  C[m*5+z]=cos(2*M_PI*(m+1)*z/5)/5;
  S[m*5+z]=-sin(2*M_PI*(m+1)*z/5)/5;
 }
 CK(cudaMemcpyToSymbol(cs,C,sizeof(C)));CK(cudaMemcpyToSymbol(sn,S,sizeof(S)));
 vector<double> partial(5*blocks);CK(cudaMalloc(&sum,partial.size()*sizeof(double)));
 double f=1/(2-cbrt''')
s=s.replace('   bool whole=', '''   charge<<<dim3(blocks,5),256>>>(a,v,sum,n,L);
   CK(cudaMemcpy(partial.data(),sum,partial.size()*sizeof(double),cudaMemcpyDeviceToHost));
   bool whole=''')
s=s[:s.index('    printf("%.1f')]+'''    double Jz=0;
    for(int k=0;k<blocks;k++)Jz+=partial[b*blocks+k];
    double row[384]={whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125,Jz*h/25};
    for(int j=0;j<4;j++)row[5+j]=proj[j];
    int m=9,R=lround(10/h);
    for(int i=R-1;i<=R+1;i++)for(int j=0;j<125;j++)row[m++]=1+x[offset+125*i+j]/(i*h);
    if(fwrite(row,sizeof(double),384,stdout)!=384)return 3;
   }
  }
''' +s[s.index('  if(t==lround(T/dt))break;'):]
Path('joint.cu').write_text(s)
