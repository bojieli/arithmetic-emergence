from pathlib import Path
import tempfile,subprocess
s=Path('model.cu').read_text()
code='#include <cassert>\n#include <cstdio>\n#define SIDE 1800\n#define REF 3\n'
code+=s[s.index('constexpr int n='):s.index('constexpr double K0')]
code+=s[s.index('__device__ int wrap('):s.index('__device__ double envelope')].replace('__device__ ','')
code+='''
int main(){
 long long count=0,high=0;
 for(int start=0;start<n;start+=L)for(int x=0;x<M;x+=x<6||x>M-8?1:47)for(int y=0;y<n;y+=y<6||y>n-8?1:83)
 for(int r=-5;r<L+5;r++){
   int w=(start+r+n)%n;
   unsigned i=point(x,y,w);
   assert(i<V);
   for(int a=0;a<3;a++)for(int j=-5;j<=5;j++)if(j!=0){
    unsigned l=neighbor(i,x,y,w,a,j);
    long long u=x+j*(a==0),v=y+j*(a==1),z=w+j*(a==2);
    if(u<0){u=-u;v=-v;}
    else if(u>n/2){u=n-u;v=-v;}
    long long expected=u+M*((n+v)%n+n*((n+z)%n));
    assert(l==expected);
    for(int h=5;h<=9;h+=4){
     if(h==5&&(r<0||r>=L))continue;
     if(h==9&&(j==-5||j==5))continue;
     int k=x+M*y+A*(h+r);
     int b=neighbor(k,x,y,h+r,a,j);
     assert(b>=0&&b<(2*h+L)*A);
     assert(b%A+1u*A*wrap(start+b/A-h)==expected);
    }
    count++;
    if(l>2147483647u)high++;
   }
 }
 printf("%lld edge checks, %lld above signed limit, V=%u, bytes=%llu\\n",count,high,V,48ULL*V+8ULL*(NS+NF)+(readlen+1)*nrec*8ULL);
}
'''
code=code.replace('x+=x<6||x>M-8?1:47','x+=x<6||x>=M-8?1:(x+47>M-8?M-8-x:47)').replace('y+=y<6||y>n-8?1:83','y+=y<6||y>=n-8?1:(y+83>n-8?n-8-y:83)')
with tempfile.TemporaryDirectory() as d:
 p=Path(d)/'check.cpp';p.write_text(code)
 b=Path(d)/'check'
 subprocess.run(['clang++','-O3','-std=c++17',str(p),'-o',str(b)],check=True)
 subprocess.run([str(b)],check=True)
