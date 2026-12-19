from pathlib import Path
import subprocess,tempfile
src=Path('coupling.cu').read_text()
fn=src[src.index('constexpr double B'):src.index('__global__')].replace('__host__ __device__','')
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'test'
 subprocess.run(['c++','-std=c++17','-x','c++','-','-o',str(p)],input='#include <initializer_list>\n#include <cmath>\n#include <cstdio>\n#include <cassert>\nusing namespace std;\n'+fn+'''
int main(){
 for(int j=1;j<3;j++){
 double last=0;
 for(double r:{24.,12.,6.,3.}){
 double err=0,n=0;
 for(int t=11200;t<=12800;t++){
 double x=factor(j,t,r),y=factor(j+2,t,r);
 assert(x>0&&y>0&&factor(0,t,r)==1&&factor(j,t,48)==1&&factor(j+2,t,48)==1);
 err+=pow(x-y,2);n+=pow(x-1,2);
 }
 printf("%d %g %g %g\\n",j,r,sqrt(err/n),last?sqrt(last/err):0.);
 if(last)assert(sqrt(last/err)>14&&sqrt(last/err)<18);
 last=err;
 }
 }
}
''',text=True,check=True)
 subprocess.run([str(p)],check=True)
