from pathlib import Path
s=Path('../../round661/gaussian/run.cu').read_text()
s=s.replace('double *b,int n','double *b,double *next,int n').replace('b[i]=first','next[i]=first')
s=s.replace('int main(',r'''
__global__ void correct(const double *a,const double *b,double *next,int n,double h,double dt,bool first){
 int r=blockIdx.x*blockDim.x+threadIdx.x;
 if(r>=n||r*h<=400)return;
 int N=n-1;double old=0,m=0,u=0,um=0,umm=0,ummm=0;
 for(int c=0;c<125;c++){
  int i=c*n+r;
  old+=b[i];m+=next[i];
  if(r>=N-1){int j=c*n+N;u+=a[j];um+=a[j-1];umm+=a[j-2];ummm+=a[j-3];}
 }
 double d=(r*h-400)/400,f=.25*dt*d*d*d;
 double corr=first?0.:f*(m-old);
 double ih=1/(12*h*h);
 if(r==N-1){
  double near=ih*(-ummm+16*umm-30*um+16*u-u);
  corr+=(first?.5:1.)*dt*dt*((umm-2*um+u)/(h*h)-near);
 }
 if(r==N){
  double heart=ih*(-umm+16*um-30*u+16*u-um);
  double dl=2*(um-u)/(h*h)-heart;
  corr=first?.5*dt*dt*(dl-2*old/h):(m+corr+dt*dt*dl+dt/h*old)/(1+dt/h)-m;
 }
 for(int c=0;c<125;c++)next[c*n+r]+=corr/125;
}
int main(''')
s=s.replace('double *a,*b;', 'double *a,*b,*next;CHECK(cudaMalloc(&next,8*N));CHECK(cudaMemset(next,0,8*N));')
s=s.replace('5000/dt','(t*dt<=2000?1.:500.)/dt').replace('>>>('+'a,b,n,h,dt,!t);swap(a,b);','>>>(a,b,next,n,h,dt,!t);correct<<<(n+127)/128,128>>>(a,b,next,n,h,dt,!t);swap(a,b);swap(a,next);')
s=s.replace('printf("%.2f','double mu=0;for(int c=0;c<125;c++)mu+=x[c*n+1]/(125*h);\n printf("%.2f').replace('%.12g\\n",t*dt','%.12g %.12g\\n",t*dt').replace('K,G,V);fflush','K,G,V,mu);fflush')
Path('run.cu').write_text(s)
