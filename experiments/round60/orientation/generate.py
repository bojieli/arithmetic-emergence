from pathlib import Path
s=Path('../../round59/directions/directions.cu').read_text()
def change(a,b):
 global s
 assert s.count(a)==1
 s=s.replace(a,b)
change('int main(int argc,char**argv){',r'''
constexpr int width=51;
constexpr int size2=width*width;
__global__ void disk(Graph g,const double4*joint,const double4*solo,double2*dest,Center c){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=size2)return;
 int X=int(round(c.x))+i%width-25, W=int(round(c.w))+i/width-25;
 int x=(X+g.m)%g.m,w=(W+g.n)%g.n;
 double dx=.2*(X-c.x),dw=.2*(W-c.w);
 int j=w*g.m*g.h+x;
 dest[i]=dx*dx+dw*dw<=25 ? make_double2(joint[j].x-solo[j].x,joint[j].y-solo[j].y):make_double2(0,0);
}
int main(int argc,char**argv){''')
change('double4 *records[2];Totals *gpu;', '''double2 *dev;CHECK(cudaMalloc(&dev,9ULL*size2*sizeof(double2)));vector<double2> host(9*size2);
 double4 *records[2];Totals *gpu;''')
change('int row=b<0?0:1;', 'if(m==150&&(a!=1||(b!=-1&&b!=1)))continue; int row=b<0?0:1;')
change('Totals sums[9];','''for(int k=0;k<9;k++)disk<<<(size2+255)/256,256>>>(g,records[1]+k*L,records[0]+k*L,dev+k*size2,cen[k+1]);
  CHECK(cudaMemcpy(host.data(),dev,9*size2*sizeof(double2),cudaMemcpyDeviceToHost));
  Totals sums[9];''')
change('puts("");','''puts("");if(fwrite(host.data()+k*size2,sizeof(double2),size2,stdout)!=size2)return 2;''')
Path('disk.cu').write_text(s)
