from pathlib import Path
s=Path('sim.cpp').read_text()
a=s.index(' force(false);')
b=s.index(' for(int s=0;s<=round((tangent?360:300)')
s=s[:a]+r'''
 if(H!=0){
   // u=r(X-1); rX transforms as a scalar evaluated at t',r'
   double B=H/2, step=copysign(dt,H);
   row result[C],mom[C];
   int next=1;
   for(int tick=0;next*h<=320;tick++){
     force(false);
     if(tick)for(int c=0;c<C;c++)for(int i=1;i<N;i++)p[c][i]+=.5*step*a[c][i];
     while(next*h<=320){
       double r=next*h,D=1-B*B*r*r, tp=B*r*r/D,rp=r/D;
       if(abs(tp-tick*step)>.50001*dt)break;
       double tau=tp-tick*step;
       double T=(1+B*B*r*r)/(D*D),R=2*B*r/(D*D);
       int mid=round(rp/h);double y=rp/h-mid;
       for(int c=0;c<C;c++){
         double x=0,px=0,rx=0;
         for(int j=-3;j<=3;j++){
           double v=1,dv=0;
           for(int k=-3;k<=3;k++)if(k!=j){
             dv=(dv*(y-k)+v)/(j-k);v*=(y-k)/(j-k);
           }
           int idx=mid+j,i=abs(idx); double sign=idx>=0?1:-1;
           double val=sign*(u[c][i]+tau*(p[c][i]+.5*tau*a[c][i]));
           x+=v*val;rx+=dv*val/h;px+=v*sign*(p[c][i]+tau*a[c][i]);
         }
         result[c][next]=x+rp-r;
         mom[c][next]=T*px+R*(1+rx);
       }
       next++;
     }
     for(int c=0;c<C;c++)for(int i=1;i<N;i++){
        p[c][i]+=.5*step*a[c][i];u[c][i]+=step*p[c][i];
     }
   }
   for(int c=0;c<C;c++)for(int i=1;i<=N;i++){
      double r=i*h,D=1-B*B*r*r;
      u[c][i]=r<=320?result[c][i]:r*(1/D-1)+400*pre[0][c][1600];
      p[c][i]=r<=320?mom[c][i]:2*B*r/(D*D);
   }
 }
 tangent=false;
''' +s[b:]
Path('map.cpp').write_text(s)
import subprocess as sp
sp.run('g++ -O3 -march=native -ffast-math map.cpp -o map',shell=True,check=True)
s=Path('jobs.py').read_text().split('jobs=[]')[0].replace("'./sim'","'./map'")
exec(s)
jobs=[(fam,h,dt,'map',H) for fam in ['mixed','pure','weak'] for h,dt in [(1,.025),(.5,.0125)] for H in [.001,-.001,.0005,-.0005]]
with ThreadPoolExecutor(6) as p:list(p.map(run,jobs))
