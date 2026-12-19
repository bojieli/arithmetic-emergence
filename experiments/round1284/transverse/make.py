from pathlib import Path
import re
src=Path('../../round1281/extended')
hdr=(src/'graph.h').read_text()
f=lambda x,y,z:25*(y%5)+5*(x%5)+z%5
with open('graph.h','w') as g:
 for name,dx,dy in [('nx',1,0),('px',-1,0),('ny',0,1),('py',0,-1)]:
  a=[f(x+dx,y+dy,z+x*dy) for y in range(5) for x in range(5) for z in range(5)]
  assert sorted(a)==list(range(125))
  print('__device__ __constant__ int '+name+'[125]={'+','.join(map(str,a))+'};',file=g)
 g.write(hdr[hdr.index('constexpr double r0'):])
s=re.sub(r'\b25\b','125',(src/'extended.cu').read_text())
for label in ('r0','r1','i0','i1'):s=s.replace(label+'[j]',label+'[j%25]')
s=s.replace(' for(int i=1;i<=n;i++){',''' for(int c=0;c<4;c++)for(int j=0;j<25;j++){
  double a=0,b=0;
  for(int y=0;y<5;y++){a+=dis[c][25*y+j];b+=vel[c][25*y+j];}
  for(int y=0;y<5;y++){dis[c][25*y+j]-=a/5;vel[c][25*y+j]-=b/5;}
 }
 for(int i=1;i<=n;i++){''',1)
s=s.replace('i<=n;i++)for(int X','i<=n;i++)for(int Y=0;Y<5;Y++)for(int X').replace('k=b*L+i*125,j=', 'k=b*L+i*125+25*Y,j=').replace('dy=x[k+5*X','dy=x[k+25*((Y+1)%5-Y)+5*X')
s=s.replace('    printf(" %.17g %.17g",total*h/125,inner*h/125);','''    double sum=0,leak=0;
    if(t==lround(T/dt))for(int i=1;i<n;i++)for(int j=0;j<25;j++){
     double xx=0,pp=0;
     for(int Y=0;Y<5;Y++){
      int k=b*L+i*125+25*Y+j;
      xx+=x[k];pp+=p[k];sum+=x[k]*x[k]+p[k]*p[k];
     }
     leak+=(xx*xx+pp*pp)/5;
    }
    printf(" %.17g %.17g %.17g",total*h/125,inner*h/125,sum?sqrt(leak/sum):0.);''')
assert 'leak/sum' in s
Path('transverse.cu').write_text(s)
