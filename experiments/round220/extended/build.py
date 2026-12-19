from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('prep=200*d,readlen=240*d,nrec=3*2*27','prep=280*d,readlen=20*d,nrec=8')
s=s[:s.index('__global__ void inject')]+r'''
__global__ void insert(double*a,double*p,double2*u,double2*v,int mode){
 int i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;
 int x=i%M,y=center(i/M%n),w=center(i/M/n);
 bool mask=mode==2||(x<=100*d&&abs(y)<=100*d&&center(wrap(w-90*d))>=-190*d&&center(wrap(w-90*d))<=190*d);
 double z=mask&&x%5==0&&y%5==0?.125:0;
 u[i]=v[i]=make_double2(z,0.);
 if(mode==0){a[i]=p[i]=0.;}
}
''' +s[s.index('__device__ double lap'):]
s=s.replace('double*src,double f){','double*src,double f,bool probe){',1)
s=s.replace('dz*dz+.5*(dx*dx+dy*dy)','dz*dz+(probe?0.:.5*(dx*dx+dy*dy))')
s=s[:s.index('__global__ void readout')] + r'''
__global__ void readout(const double*a,const double2*u,double*out){
 int w=threadIdx.x*60*d;
 if(threadIdx.x>=4)return;
 double z=0.;
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
  int i=point(x,y,w);
  double h=a[i]-lap(a,i,i%M,i/M%n,w)/C;
  z+=gamma0*h*rsqrt(1.+h*h);
 }
 out[threadIdx.x*2]=u[point(0,0,w)].x/.125;
 out[threadIdx.x*2+1]=z/25;
}
''' +s[s.index('int main()'):]
s=s.replace('(S,u,v,src,f);','(S,u,v,src,f,t>=prep);')
s=s.replace('48ULL*V','16ULL*V').replace('copy(u,2,2);copy(v,4,2);','')
s=s.replace('if(k&&mode==1)checkpoint(false);','''if(k&&mode)checkpoint(false);
  for(int j=0;j<5;j++){cs[j]=cos(2*M_PI*j*sign/5);si[j]=sin(2*M_PI*j*sign/5);}
  OK(cudaMemcpyToSymbol(co,cs,40));OK(cudaMemcpyToSymbol(sn,si,40));''')
s=s.replace('inject<<<NB,BS>>>(a,p,u,v,mode,sign);','insert<<<NB,BS>>>(a,p,u,v,mode);')
s=s.replace('readout<<<nrec,BS>>>(a,out+t*nrec);','readout<<<1,4>>>(a,u,out+t*nrec);')
Path('model.cu').write_text(s)
