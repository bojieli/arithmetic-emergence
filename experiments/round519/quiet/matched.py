from pathlib import Path
s=Path('single.cu').read_text().replace('double impulse,double ctr){','double impulse,double ctr,const double *hist,int it,double Q){')
s=s.replace(' if(i>=R-2||j<2||j>=Z-2){for(int k=0;k<25;k++){int pos=k*R*Z+idx;out[pos]=x[pos]+dt*v[pos];}return;}','')
s=s.replace(' #pragma unroll\n for(int u=0;u<5;u++){',''' double corr=0.,next=0.;
 if(r>h*(R-1)-200){
    int index=it-int(round(r/dt));
    if(index>=0){
      const double *at=hist+3*index;
      double C=Q/r,mu=z/r;
      next=C*(at[3]-mu*(at[4]/r+at[5]));
      corr=(1-damp)*(next-C*(at[0]-mu*(at[1]/r+at[2])))/dt;
    }
 }
 if(i>=R-2||j<2||j>=Z-2){for(int k=0;k<25;k++){int pos=k*R*Z+idx;out[pos]=-Q/r+next;}return;}
 #pragma unroll
 for(int u=0;u<5;u++){''',1)
s=s.replace('v[n]=damp*vel;','v[n]=damp*vel+corr;')
s=s.replace(' for(int i=0;i<=N;i++){',''' double *hist;ck(cudaMalloc(&hist,(N+2)*3*8));
 double Q;
 if(fread(&Q,8,1,stdin)!=1||fread(p,8,(N+2)*3,stdin)!=(N+2)*3)return 7;
 ck(cudaMemcpy(hist,p,8*(N+2)*3,cudaMemcpyHostToDevice));
 for(int i=0;i<=N;i++){''').replace('dt/2,imp,ctr);','dt/2,imp,ctr,hist,i,Q);')
Path('matched.cu').write_text(s)
