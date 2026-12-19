import math,tempfile,subprocess
from pathlib import Path
c=Path('coupling.cu').read_text()
s=c[c.index('constexpr double B'):c.index('__global__ void drift')].replace('__host__ __device__ ','')
with tempfile.TemporaryDirectory() as d:
 exe=d+'/factor'
 subprocess.run(['c++','-std=c++17','-x','c++','-','-o',exe],input=('#include <cmath>\n#include <cstdio>\nusing namespace std;\n'+s+'int main(){ for(int i=0;i<5;i++) for(int j=1;j<1000;j++)printf("%.17g\\n",factor(i,10000.+4*j,j*.75));}').encode(),check=True)
 values=list(map(float,subprocess.check_output([exe]).split()))
def f(t,e):
 x=(t-12000)/576
 return t+e*576*max(0,1-x*x)**6/(12/math.sqrt(11)*(10/11)**5)
def deriv(t,e):return (f(t+.001,e)-f(t-.001,e))/.002
for k,v in enumerate(values):
 arm=k//999;j=k%999+1
 e=[0,0,0,.02,-.02][arm];s=j*.75/math.sqrt(.2375)
 a=10000+4*j-s;b=a+2*s
 assert abs(v-deriv(a,e)*deriv(b,e)*((b-a)/(f(b,e)-f(a,e)))**2)<1e-8
print(len(values),min(values),max(values))
