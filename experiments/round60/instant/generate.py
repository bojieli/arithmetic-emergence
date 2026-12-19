from pathlib import Path
s=Path('../../round59/volume/volume.cu').read_text()
s=s.replace('v=.35,c2=1.01','v=atof(argv[3]),c2=1.01')
assert 'atof(argv[3])' in s
s=s.replace('int main(int argc', '''
__global__ void slices(Graph g,const double4*joint,const double4*solo,double2*out,double W){
 int w=blockIdx.x*256+threadIdx.x;
 if(w>=g.n)return;
 double dw=.2*remainder(w-W,double(g.n)),A=0,B=0;
 for(int x=0;x<g.m;x++){
  double X=.2*remainder(double(x),double(g.m));
  if(X*X+dw*dw>25)continue;
  int k=w*g.m*g.h+x;
  A+=joint[k].x-solo[k].x; B+=joint[k].y-solo[k].y;
 }
 out[w]=make_double2(A,B);
}
int main(int argc''')
s=s.replace(' double4 *records',' double2 *ring;CHECK(cudaMalloc(&ring,9*n*sizeof(double2)));vector<double2> hRing(n*9);\n double4 *records')
s=s.replace('  Totals sums[9];','''  for(int k=0;k<9;k++)slices<<<(n+255)/256,256>>>(g,records[1]+k*L,records[0]+k*L,ring+k*n,cen[k+1].w);
  CHECK(cudaMemcpy(hRing.data(),ring,9*n*sizeof(double2),cudaMemcpyDeviceToHost));
  Totals sums[9];''')
s=s.replace('   puts("");','''   for(int w=0;w<n;w++){
      if(abs(.2*remainder(w-cen[k+1].w,double(n)))<=5)printf(" %d %.17g %.17g",w,hRing[k*n+w].x,hRing[k*n+w].y);
   }
   puts("");''')
Path('test.cu').write_text(s)
