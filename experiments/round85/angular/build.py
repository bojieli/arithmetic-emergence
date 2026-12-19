from pathlib import Path
from geometry import cuda
s=Path('jets.cu').read_text().replace('// GEOMETRY',cuda())
Path('full.cu').write_text(s)
s=Path('paired.cu').read_text()
s=s[:s.index('struct Read')]+cuda()+"""
__global__ void measure(const double*d,double*out){
 int j=threadIdx.x;if(j>60)return;
 int a=blockIdx.x,x=(ringX[a]+500)%500,y=(ringY[a]+500)%500;
 int site=D*(j+30)+5*(500*x+y);
 double val=0;for(int z=0;z<5;z++)val+=d[site+z];
 out[a*61+j]+=val/10;
}
"""+s[s.index('int main('):]
s=s.replace('Read* out;','double* out;').replace('256*61*sizeof(Read)','37*61*sizeof(double)').replace('vector<Read> obs(256*61);','vector<double> obs(37*61);')
s=s.replace('for(int a=-1;a<=2;a++)for(int b=-1;b<=2;b++){','for(int a:{-1,1,2,4})for(int b:{-1,1,2,4}){\n  OK(cudaMemset(out,0,37*61*8));')
s=s.replace('measure<<<1,128>>>(u,d,out+t*61);','if(t>=216)measure<<<37,64>>>(d,out);').replace('sizeof(Read)','sizeof(double)')
Path('finite.cu').write_text(s)
