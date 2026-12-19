from pathlib import Path
s=Path('run.cu').read_text()
a=s.index(' int r=',s.index('void correct'))
b=s.index(' double d=',a)
s=s[:a]+''' int r=blockIdx.x+401,c=threadIdx.x;
 int N=n-1,i=c*n+r;
 double old=0,m=0,u=0,um=0,umm=0,ummm=0;
 if(c<125){
  old=b[i];m=next[i];
  if(r>=N-1){int j=c*n+N;u=a[j];um=a[j-1];umm=a[j-2];ummm=a[j-3];}
 }
 __shared__ double sums[6][4];
 double v[6]={old,m,u,um,umm,ummm};
 int lane=c%32;
 for(int q=0;q<(r>=N-1?6:2);q++){
  for(int d=16;d;d/=2)v[q]+=__shfl_down_sync(0xffffffff,v[q],d);
  if(!lane)sums[q][c/32]=v[q];
 }
 __syncthreads();
 for(int q=0;q<(r>=N-1?6:2);q++){
  v[q]=sums[q][0]+sums[q][1]+sums[q][2]+sums[q][3];
 }
 old=v[0];m=v[1];u=v[2];um=v[3];umm=v[4];ummm=v[5];
''' +s[b:]
s=s.replace('for(int c=0;c<125;c++)next[c*n+r]+=corr/125;', 'if(c<125)next[i]+=corr/125;').replace('correct<<<(n+127)/128,128>>>','correct<<<n-401,128>>>').replace(' int ids[625]', ' if(h!=1)return 6;\n int ids[625]')
Path('fast.cu').write_text(s)
