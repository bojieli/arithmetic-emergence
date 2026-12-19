from pathlib import Path
s=Path('../collision.cu').read_text().replace('double z=amp*exp(-.5*x*x/(1.4*1.4));','''double z=amp*exp(-.5*x*x/(1.4*1.4));
 if(dir==2){
    x-=8.4;
    z=amp*exp(.5-.5*x*x/(1.4*1.4));
    q[i]=z*x/1.4;
    prev[i]=q[i]+r.h*z*(1.-x*x/(1.4*1.4))/1.4;
    return;
 }''')
s=s.replace('const double*q,const Z*S,Row*part,double g,double gp){','const double*q,const double*prev,const Z*S,Row*part,double g,double gp){')
s=s.replace('row.y[4]=q[i];row.y[5]=q[i]*q[i];','''row.y[4]=q[i];double Q=q[i]/g,vel=(Q-prev[i]/gp)/r.h;
   row.y[5]=Q*Q+vel*vel;
   Vertex point(i,r);
   for(int a=0;a<6;a++){
     int l=a<3?1:5;
     double grad=(q[i+point.off(a%3,l,r)]/g-Q)/r.e;
     row.y[5]+=(a<3?r.k:r.H)*grad*grad;
   }''')
s=s.replace('(r,u,p,q,S,part,g,gp);','(r,u,p,q,prev,S,part,g,gp);')
s=s.replace('printf("\\n");fflush(stdout);','''double slab=0.,peak=0.;
    for(int a=0;a<m;a++)if(fabs(remainder(a*h-xc,(double)L))<=4.+1e-10){
       slab+=rows[a].y[5]/N; peak=max(peak,rows[a].y[9]);
    }
    printf(" %.17g %.17g\\n",slab,peak);fflush(stdout);''')
Path('coast.cu').write_text(s)
