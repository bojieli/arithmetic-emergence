from pathlib import Path
s=Path('canon.cu').read_text().replace('constexpr int NS=57;',r'''
struct Split{double a,b,c;};
__global__ void sectors(const T*p,const T*pp,Split*flux,int N,T ro,T width,T damp,T dt){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=N*N*N)return;
 int x=j/(N*N),y=j/N%N,w=j%N;
 int dx=x-N/2,dy=y-N/2,dw=w-N/2;
 T rad=sqrtf(float(dx*dx+dy*dy+dw*dw));
 if(rad<=ro-width||rad>=ro)return;
 T t=(rad-ro+width)/width;
 double s=dt*(damp*t*t);
 double a=0,b=0,c=0,d=0,e=0;
 #pragma unroll
 for(int z=0;z<5;z++){
  int k=idx(x,y,z,w,N);
  double v=.1*(p[k]+pp[k]);
  a+=v;b+=v*cs[z];c+=v*sn[z];d+=v*cs[2*z%5];e+=v*sn[2*z%5];
 }
 flux[j].a+=s*a*a;flux[j].b+=2*s*(b*b+c*c);flux[j].c+=2*s*(d*d+e*e);
}
__global__ void points(const T*q,const T*p,const T*pp,double*out,int k,int N,int R){
 int a=threadIdx.x;
 if(a>=50)return;
 int z=a%5,j=a/5,l=j?((j-1)%3+2)*R:0;
 int x=N/2+(j>=1&&j<=3?l:0),y=N/2+(j>=4&&j<=6?l:0),w=N/2+(j>=7&&j<=9?l:0);
 int i=idx(x,y,z,w,N);
 out[k*100+a]=q[i];out[k*100+50+a]=k?.5*(p[i]+pp[i]):p[i];
}
constexpr int NS=60;''')
s=s.replace('Stat*buf,int N,int R,int first,int free_mode','Stat*buf,const Split*flux,int N,int R,int first,int free_mode').replace('  a.u[26]=','  a.u[57]=flux[j].a;a.u[58]=flux[j].b;a.u[59]=flux[j].c;\n  a.u[26]=')
s=s.replace(' auto buf=alloc<Stat>', ''' auto flux=alloc<Split>(n/5);
 CK(cudaMemset(flux,0,(n/5)*sizeof(Split)));
 int nt=lround(Tmax/dt)+1;
 auto point=alloc<double>(size_t(nt)*100);
 auto buf=alloc<Stat>''')
s=s.replace('  if(sample){\n   CK(cudaGetLastError());', '''  if(bc==1&&k>0)sectors<<<nb,128>>>(p,pp,flux,N,N/2-16,width,damp,dt);
  points<<<1,64>>>(q,p,pp,point,k,N,R);
  if(sample){
   CK(cudaGetLastError());''')
s=s.replace('b,pr,buf,N,R,k==0,lin','b,pr,buf,flux,N,R,k==0,lin')
s=s.replace(' fprintf(stderr,"%d R', ''' vector<double> result(size_t(nt)*100);
 CK(cudaMemcpy(result.data(),point,result.size()*8,cudaMemcpyDeviceToHost));
 FILE*f=fopen(getenv("POINTS"),"wb");if(!f)return 5;
 if(fwrite(result.data(),8,result.size(),f)!=result.size())return 5;fclose(f);
 fprintf(stderr,"%d R''')
Path('channel.cu').write_text(s)
