# Usage: python3 build408.py core.cu out.cu [wide]
# Applies exactly the R397 build1.py edits (physical spacing h=540/N) but with the physical length as macro PHYS
# (default 540 -> identical numerics) and, with "wide", 64-bit site indices (identical arithmetic, allows N>=740).
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text();wide=len(sys.argv)>3
def edit(a,b,n=1):
 global s
 assert s.count(a)==n,(a,s.count(a))
 s=s.replace(a,b)
# --- R397 build1.py edits, 540 -> PHYS
edit('double rr=sqrt(double(dx*dx+dy*dy+dw*dw))','double h=PHYS/N,rr=h*sqrt(double(dx*dx+dy*dy+dw*dw))')
edit('double ang=dw*K','double ang=(dw*h)*K')
edit('return {grad,sum};','T inv=T(N/PHYS);return {grad*inv*inv,sum*inv*inv};')
edit('rad=sqrtf(float(dx*dx+dy*dy+dw*dw))','rad=sqrtf(float(dx*dx+dy*dy+dw*dw))*T(PHYS/N)')
edit('N,N/2-16,width','N,PHYS/2-16,width')
edit('int(round(center))','int(round(center/(PHYS/N)))')
edit('  int dx=x-N/2,dy=y-N/2,dw=w-N/2;','  double spacing=PHYS/N,dx=(x-N/2)*spacing,dy=(y-N/2)*spacing,dw=(w-N/2)*spacing;')
edit('1-abs(delta)','1-abs(delta)/spacing')
edit('int side=4*R+3','int side=2*int(ceil(2*R/(PHYS/N)))+3')
s=s.replace('#include <string>','#ifndef PHYS\n#define PHYS 540.\n#endif\n#include <string>',1)
if wide:
 # 64-bit indexing only
 edit('__device__ inline int idx(int x,int y,int z,int w,int N){return (((x*N+y)*5+z)*N+w);}',
      '__device__ inline long long idx(int x,int y,int z,int w,int N){return (((long long)(x*N+y)*5+z)*N+w);}')
 edit('int z=r%5,y=r/5%N,x=r/(5*N),i=r*N+w;','int z=r%5,y=r/5%N,x=r/(5*N);long long i=(long long)r*N+w;',2)
 edit('int N,int i)','int N,long long i)',1) if False else None
 s=s.replace('int w,int N,int i)','int w,int N,long long i)')
 s=s.replace('int i,int x,int y,int w,int N)','long long i,int x,int y,int w,int N)')
 edit('int s=i+(wrap(b+5,N)-b)*d,t=i+(wrap(b-5,N)-b)*d;','long long s=i+(long long)(wrap(b+5,N)-b)*d,t=i+(long long)(wrap(b-5,N)-b)*d;')
 s=s.replace('q[i+(wrap(b+10,N)-b)*d]','q[i+(long long)(wrap(b+10,N)-b)*d]').replace('q[i+(wrap(b-10,N)-b)*d]','q[i+(long long)(wrap(b-10,N)-b)*d]')
 edit('   int i=idx(x,y,z,w,N);','   long long i=idx(x,y,z,w,N);')
 edit('assert(N%10==0&&N<740&&N>40);','assert(N%10==0&&N<1280&&N>40);')
 edit('int d=j==0?5*N*N:j==1?5*N:1;','',0) if False else None
Path(sys.argv[2]).write_text(s)
