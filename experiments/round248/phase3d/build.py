from pathlib import Path
s=Path('parent.cu').read_text().replace('M=n/2+1','M=n').replace('nrec=8','nrec=3*n+42*(n/5),tail=21*25*4')
s=s.replace(' if(x>n/2){x=n-x;y=-y;}','')
s=s[:s.index('__global__ void insert')]+'''
__global__ void insert(double*a,double*p,double2*u,double2*v,int mode,int j,double re,double im){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%n,y=i/n%n;
 double z=.125*wave[(x+j)%5];
 double h=z*co[(j*y)%5],g=z*sn[(j*y)%5];
 u[i]=make_double2(h,g);v[i]=make_double2(re*h-im*g,im*h+re*g);
 if(mode==0){a[i]=p[i]=0.;}
}
''' +s[s.index('__device__ double lap'):]
s=s[:s.index('__global__ void readout')]+'''
__device__ int Xpos(int j){return j==0?0:j==1?50*d:55*d;}
__device__ int Ypos(int j){return j==2?-35*d:0;}
__global__ void profile(const double*S,double*out){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=nrec)return;
 int line=i<3*n?i/n:(i-3*n)/(n/5)/7%3;
 int x=Xpos(line),y=Ypos(line),w=i%n;
 if(i>=3*n){
  int j=(i-3*n)/(n/5);w=(j%7)*30*d;
  int off=center((i%(n/5))*5);
  if(j<21)x+=off;else y+=off;
 }
 double z=0;
 for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++){
  double h=S[point(x+a,y+b,w)];
  z+=gamma0*h*rsqrt(1.+h*h);
 }
 out[i]=z/25.;
}
__global__ void sample(const double2*u,const double2*v,double*out){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=21*25)return;
 int r=i/25/7,s=i/25%7;
 int k=point(Xpos(r)+i%5-2,Ypos(r)+i/5%5-2,s*30*d);
 out[i*4]=u[k].x;out[i*4+1]=u[k].y;out[i*4+2]=v[k].x;out[i*4+3]=v[k].y;
}
''' +s[s.index('int main()'):]
s=s.replace('int mode,sign;if(scanf("%d%d",&mode,&sign)!=2)return 1;', '''int mode,sign,j;if(scanf("%d%d%d%lf%lf",&mode,&sign,&j,&re,&im)!=5)return 1;
  for(int h=0;h<5;h++)if(scanf("%lf",cell+h)!=1)return 1;
  OK(cudaMemcpyToSymbol(wave,cell,40));''')
s=s.replace('insert<<<NB,BS>>>(a,p,u,v,mode);','insert<<<NB,BS>>>(a,p,u,v,mode,j,re,im);')
s=s.replace('for(int t=0;t<=readlen;t++){\n   readout<<<1,4>>>(a,u,out+t*nrec);\n   if(t<readlen)step(prep+t);','for(int t=0;t<readlen;t++){\n   step(prep+t);\n   if(k==0)profile<<<(nrec+BS-1)/BS,BS>>>(S,out+t*nrec);')
s=s.replace('  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;', '''  int cursor=k==0?readlen*nrec:0;
  sample<<<3,BS>>>(u,v,out+cursor);
  OK(cudaMemcpyFromSymbol(&bad,fault,4));if(bad)return 7;''')
s=s.replace('out,records.size()*8,cudaMemcpyDeviceToHost','out,(cursor+tail)*8,cudaMemcpyDeviceToHost').replace('records.data(),8,records.size(),stdout)!=records.size()','records.data(),8,cursor+tail,stdout)!=cursor+tail')
s=s.replace('trial %d %d\\n",mode,sign','trial %d %d %d\\n",mode,sign,j')
Path('model.cu').write_text(s)
