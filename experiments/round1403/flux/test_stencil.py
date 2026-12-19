from pathlib import Path
import numpy as np,re,tempfile,subprocess
s=Path('equilibrium.cu').read_text()
head=Path('graph.h').read_text().replace('__device__','').replace('__constant__','')
body=s[s.index(' double q[7]'):s.index(' int j=threadIdx.x;')].replace('L*blockIdx.y','0')
src='''#include <cstdio>
#include <cmath>
'''+head+'''
int main(){
 double B=.95,h=.5,cs[10],sn[10];
 for(int k=0;k<10;k++){cs[k]=cos(2*M_PI*(1+k/5)*(k%5)/5)/5;sn[k]=-sin(2*M_PI*(1+k/5)*(k%5)/5)/5;}
 const int n=72,L=125*(n+1);
 double x[L],p[L],sum[7]={};
 fread(x,sizeof(double),L,stdin);fread(p,sizeof(double),L,stdin);
 for(int i=0;i<(n-1)*25;i++){
'''+body+'''
 for(int f=0;f<7;f++)sum[f]+=q[f];}
 fwrite(sum,sizeof(double),7,stdout);}
'''
x,p=np.random.default_rng(1403).normal(size=(2,73,125))*.04
x[[0,-1]]=p[[0,-1]]=0
with tempfile.TemporaryDirectory() as folder:
 path=Path(folder)/'test'
 subprocess.run(['c++','-std=c++17','-x','c++','-','-o',path],input=src.encode(),check=True)
 a=np.frombuffer(subprocess.check_output([path],input=x.tobytes()+p.tobytes()),dtype=float)
def ft(y):return np.fft.rfft(y.reshape(-1,25,5),axis=-1)[:,:,1:]/5
u=x[1:-1];r=np.arange(1,72)[:,None]*.5
weight=np.clip((24-r[:,0])/.5+.5,0,1)
def pair(y):return ((ft(u)*ft(y).conj()).imag*[1,2]).sum(axis=(1,2))
def L(y):
 out=-4*y
 for k in ('nx','px','ny','py'):
  j=np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',head)[1],sep=',',dtype=int)
  out+=y[:,j]
 return out
charge=pair(p[1:-1]);flux=pair(.95*(x[2:]+x[:-2]-2*u)/.25)
c=pair((2*u*L(u)+L(u*u))/(16*r));q=pair(u*L(u*u)/(16*r*r))
exact=pair((1+u/r)*L(u*(2+u/r))/16)
assert abs(c+q-exact).max()<1e-13
target=[charge.sum(),weight@charge,weight@c,weight@q,(1-weight)@c,(1-weight)@q,weight@flux]
assert abs(a-target).max()<1e-12
print('seven stencil sums',abs(a-target).max())
