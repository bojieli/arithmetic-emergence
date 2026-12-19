from pathlib import Path
s=Path('../motion/model.cu').read_text()
s=s.replace('int hop=t?5:1;','int hop=t?4:2;')
s=s.replace('__global__ void inject','__global__ void inject')
s=s.replace('bool upper,double momentum0){','bool upper,double momentum0,const double2*waveq,const double2*wavep){')
s=s.replace('  q[i]=f+env*cr;', '''  if(mode==4)f=g=6.612578568528557e-05;
  if(SPECTRAL){
   q[i]=f+amp*(waveq[k].x*co[z]-waveq[k].y*si[z]);
   p[i]=g+amp*(wavep[k].x*co[z]-wavep[k].y*si[z]);
   continue;
  }
  q[i]=f+env*cr;''')
s=s.replace('int main(){',Path('coeff.inc').read_text()+Path('predecessor.inc').read_text()+'\nint main(){')
s=s.replace(' for(int i=0;i<cases;i++){',''' double2*f=nullptr,*v=nullptr,*old=nullptr;
 if(SPECTRAL){f=(double2*)alloc(2ULL*V);v=(double2*)alloc(2ULL*V);old=(double2*)alloc(2ULL*V);}
 auto response=[&](double p){
  envelope<<<NB,BS>>>(f,center,p);
  OK(cudaMemset(v,0,V*sizeof(double2)));
  OK(cudaMemset(old,0,V*sizeof(double2)));
  for(int t=degree;t>=0;--t){
   clenshaw<<<NB,BS>>>(f,v,old,t);swap(v,old);
  }
  speedmoments<<<NB,BS>>>(f,v,partial);
  reduce<<<NC,BS>>>(partial,output);
  double y[2];OK(cudaMemcpy(y,output,sizeof(y),cudaMemcpyDeviceToHost));
  return y[1]/y[0];
 };
 int prev_r=-1;double prev_speed=-5,prev_root=0.;
 for(int i=0;i<cases;i++){''')
s=s.replace('  OK(cudaMemset(output,0,host.size()*8));','''  if(SPECTRAL){
   if(prev_r!=r||prev_speed!=speed){
    double p=prev_r==r&&prev_speed==-speed?-prev_root:momentum0;
    double y=response(p);
    if(fabs(y-speed)>1.e-10){
     double p2=p*1.15,y2=response(p2);
     for(int t=0;t<9&&fabs(y2-speed)>1.e-10;t++){
      double np=p2+(speed-y2)*(p2-p)/(y2-y);
      p=p2;y=y2;p2=np;y2=response(p2);
     }
     p=p2;y=y2;
    }
    fprintf(stderr,"calibration %d %.17g %.17g %.17g\\n",r,speed,p,y);
    if(!isfinite(y)||fabs(y-speed)>1.e-8)return 12;
    prev_r=r;prev_speed=speed;prev_root=p;
   }
   momentum0=prev_root;
  }
  OK(cudaMemset(output,0,host.size()*8));''')
s=s.replace('upper,momentum0);','upper,momentum0,f,v);')
Path('model.cu').write_text(s)
