from pathlib import Path
s=Path('base.cu').read_text()
s=s.replace('int main(int argc', '''
__global__ void rescale(double*u,double*p,int n,double factor){
 int i=blockIdx.x*256+threadIdx.x;
 if(i<n){u[i]*=factor;p[i]*=factor;}
}
__global__ void totalE(const Moment* part,int nb,double*e){
 double v=0;
 for(int i=threadIdx.x;i<nb;i+=256)v+=part[i].e;
 double t=sum256(v);
 if(!threadIdx.x)*e=t;
}
int main(int argc''')
i=s.index(' for(int probe=');j=s.index('   apply<<<',i)
s=s[:i]+''' double *en; CHECK(cudaMalloc(&en,sizeof(double)));
 auto energy=[&](double*u,double*p){
  moments<<<nb,256>>>(graph,u,p,weights,part,0);
  totalE<<<1,256>>>(part,nb,en);
  double val;CHECK(cudaMemcpy(&val,en,8,cudaMemcpyDeviceToHost));return val;
 };
 double background=energy(U,P),target[2]={};
 for(int probe=0;probe<2;probe++)for(int blank=0;blank<2;blank++){
   int R=probe==0?4:8;
   int shift=0,zero=0;
   double phase=0;
'''+s[j:]
i=s.index('   CHECK(cudaMemset(out')
s=s[:i]+'''   for(int sign=0;sign<2;sign++){
    double *u=ua[sign], *p=pa[sign];
    double raw=energy(u,p),factor=1.,work=raw-(blank?0:background),lower=0,upper=0;
    if(!blank) target[sign]=work;
    else {
     for(int it=0;it<14;it++){
       double a=sqrt(target[sign]/work);
       if(fabs(a-1)<1e-10)break;
       rescale<<<nb*5,256>>>(u,p,N,a);factor*=a;
       work=energy(u,p);
     }
     rescale<<<nb*5,256>>>(u,p,N,.999);lower=energy(u,p);
     rescale<<<nb*5,256>>>(u,p,N,1.001/.999);upper=energy(u,p);
     rescale<<<nb*5,256>>>(u,p,N,1./1.001);work=energy(u,p);
     if(!(lower<work && work<upper && fabs(work/target[sign]-1)<1e-7))return 5;
    }
    printf("E %d %d %d %d %d %.17g %.17g %.17g %.17g %.17g %.17g %.17g\\n",axis,extended,probe,blank,sign,background,raw,target[sign],factor,work,lower,upper);
   }
'''+s[i:]
Path('write.cu').write_text(s)
