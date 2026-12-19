from pathlib import Path
s=Path('../volume/volume.cu').read_text()
def sub(old,new):
 global s
 assert s.count(old)==1,old
 s=s.replace(old,new)
sub('double* q,double W,int a','double* q,Center source,int a')
sub('double X=.2*remainder(double(x),double(g.m)),Y=.2*remainder(double(y),double(g.h)),Z=.2*remainder(w-W,double(g.n)),','double X=.2*remainder(x-source.x,double(g.m)),Y=.2*remainder(double(y),double(g.h)),Z=.2*remainder(w-source.w,double(g.n)),')
sub('int angle=(tick==0?z-b*y:a*x+phase)%5;', 'int q0=int(round(source.x)); int angle=(tick==0?z-(b+q0)*y:a*(x-q0)+phase)%5;')
sub('Totals*dest,double W,double start','Totals*dest,Center now,Center start')
sub('double X=.2*remainder(double(x),double(g.m)),Y=.2*remainder(double(y),double(g.h));','double Y=.2*remainder(double(y),double(g.h));')
sub('double D=.2*remainder(w-((1-k)*W+k*start),double(g.n));','double D=.2*remainder(w-((1-k)*now.w+k*start.w),double(g.n)); double X=.2*remainder(x-((1-k)*now.x+k*start.x),double(g.m));')
sub('int m=atoi(argv[1]),n=m*2,h=m,R=atoi(argv[2])','int axis=atoi(argv[1]),m=atoi(argv[2]),n=300,h=150,R=10')
sub('for(int k=-n/2;k<=n/2;k++)amp[k+m+n]=osc(gamma*(-j*.2-v*.2*k/c2));','for(int k=-(m+n)/2;k<=(m+n)/2;k++)amp[k+m+n]=osc(gamma*(-j*.2-v*.2*k*(axis==2?sqrt(.5):1.)/c2));')
sub('j?p:u,0,v,0,-j*.2','j?p:u,axis,v,0,-j*.2')
sub('g,u,cen[0].w,a,b,phase','g,u,cen[0],a,b,phase')
sub('gpu+k,cen[k+1].w,cen[0].w','gpu+k,cen[k+1],cen[0]')
sub('printf("%d %d %d %d %d %.17g %.17g",m,blank,a,b,times[k]-2,cen[0].w,cen[k+1].w);','printf("%d %d %d %d %d %d %.17g %.17g %.17g %.17g",axis,m,blank,a,b,times[k]-2,cen[0].x,cen[0].w,cen[k+1].x,cen[k+1].w);')
Path('directions.cu').write_text(s)
