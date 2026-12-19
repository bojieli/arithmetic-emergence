from pathlib import Path
s=Path('original.cu').read_text().replace('double scale){','double scale,int q){').replace('z+500+r*x','z+2500+r*q*x')
s=s.replace('struct Read{double re,im,v;};','''struct Read{double re,im,v,var,vel,edges,feed;};
__device__ double f(double x){return x*(.1*log(fmax(x*x,1e-100))-1);}
__device__ double mean5(const double*u){double s=0;for(int z=0;z<5;z++)s+=u[z];return s/5;}''')
s=s.replace('double*u,Read*out','double*u,const double*p,Read*out')
s=s.replace(' out[w-30]={re/500,im/500,v/5};',''' double vm=v/5,pm=mean5(p+w*D),var=0,vel=0,edges=0,feed=0;
 for(int z=0;z<5;z++){
   double x=u[w*D+z],dx=x-vm,dv=(dx-(p[w*D+z]-pm))/.2;
   var+=dx*dx;vel+=dv*dv;feed+=f(x);
   for(int axis=0;axis<3;axis++)for(int j:{-1,1})for(int l:{1,5}){
      int site=axis==0?D*w+5*n*wrap(j*l):axis==1?D*w+5*wrap(j*l):D*(w+j*l);
      double d=(u[site+z]-mean5(u+site))-dx;
      edges+=.5*(l==1?.20890894205034952:1.)*d*d;
   }
 }
 out[w-30]={re/500,im/500,vm,var/5,vel/5,edges/5,feed/5-f(vm)};'''.replace('for(int j:{-1,1})for(int l:{1,5})','for(int j=-1;j<=1;j+=2)for(int l=1;l<=5;l+=4)'))
s=s.replace(' double sign=2*atof(argv[1]);',' int q=atoi(argv[2]); double sign=2*atof(argv[1]);').replace('cos(pi*t/32)));','cos(pi*t/32)),q);').replace('1,128>>>(u,out','1,128>>>(u,p,out')
Path('test.cu').write_text(s)
