__device__ double unit(int x,int y,int plate,int phase){
 unsigned z=(x+256)+512u*(y+256)+262144u*(2*phase+plate)+KEY;
 z^=z>>16;z*=0x7feb352du;z^=z>>15;z*=0x846ca68bu;z^=z>>16;
 return (z+.5)/4294967296.;
}
__global__ void inject(double*q,int label,int phase,int plate,int late,int mode,double eps){
 int i=blockIdx.x*256+threadIdx.x;if(i>=D)return;
 int y=i/5%Y-Y/2,x=i/(5*Y)-X/2,z=i%5;
 if(abs(x)>135||abs(y)>155)return;
 int r=(y+500)%5;
 double u=unit(x,y,plate,phase);
 bool stripe=(r==1||r==4);
 bool delay=plate==0?(mode==16&&u<eps)||(mode==17&&stripe):
          (mode==11)||((mode==12||mode==13)&&u<eps)||(mode==14&&stripe)||(mode==15&&r&&u<.5);
 if(late!=delay)return;
 double delta=0;
 if((mode==1&&!plate)||(mode==2&&plate)||(mode>=3&&mode<=7)||(mode==10&&r))delta=u<.5?-eps:eps;
 if(mode==8||mode==9)delta=r==0?0:r<3?eps:-eps;
 if(mode==18)delta=eps*y/25.;
 if(mode==19||mode==20)delta=eps*sqrt(3.)*(2*u-1);
 if(mode==21)delta=eps;
 int k=plate?10*((z+5000-label*y)%5):2*((5*label*x+y+5000)%25);
 double a=delta==0?C[k]:C[k]*cos(delta)-S[k]*sin(delta);
 if(plate)q[i+(W/2-5)*D]+=.05*a;
 else q[i+(W/2+5)*D]+=.80*a*(((x+y+5)&1)?-1:1);
}
