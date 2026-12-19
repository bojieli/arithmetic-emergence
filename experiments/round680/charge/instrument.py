from pathlib import Path
add=r"""
      if(rr[p]<160.){
       auto dv=[&](int z,int s){return z==0?0.:(8*(u[p+s]-u[p-s])+(z==1?x:u[p-2*s])-u[p+2*s])/(12*h);};
       double dx=dv(i,n2),dy=dv(j,n),dz=dv(k,1),R=rr[p];
       double dr=R?h*(i*dx+j*dy+k*dz)/R:0.;
       double kin=.5*v*v,pot=sq(x)*m/8,gg=.5*(dx*dx+dy*dy+dz*dz);
       double jac=wt[p]/C;
       double a0=fmin(1.,(160.-R)/80),b0=1-a0;
       double a2=a0*a0,b2=b0*b0,a4=a2*a2,b4=b2*b2;
       double chi=jac*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
       double w=jac*(630./80.)*a4*b4;
       val[8]+=chi*(kin+gg+pot);
       val[9]+=chi*.5*x*m;
       val[10]-=chi*v*(R*dr+x);
       val[11]+=w*(R*(dr*dr+kin-gg-pot)+x*dr);
       val[12]+=chi*v;
       val[13]+=w*dr;
       val[14]-=w*v*dr;
       val[15]-=w*x/(R?R:1.);
       val[16]+=w*v;
       val[17]+=chi*lap;
       val[18]+=chi*(x<=-1);
       val[19]+=w*(v+dr+x/(R?R:1.))*(v+dr+x/(R?R:1.));
      }
"""
for gpu in [False,True]:
 f=Path('../../round675/open/cube.cu' if gpu else '../../round673/open/cube.cpp')
 s=f.read_text()
 s=s.replace('if(rr[p]<=100.){',add+'\n      if(rr[p]<=100.){')
 s=s.replace('if(N<5','if(layer<160||N*h<=160+2*h||linear||C!=125)return 3;\n if(N<5')
 s=s.replace('round(50/dt)','round(1/dt)').replace('*dt-50)','*dt-1)')
 if gpu:
    s=s.replace('val[8]={}', 'val[20]={}').replace('rows[8][8]','rows[20][8]').replace('q<8;q++','q<20;q++').replace('threadIdx.x<8','threadIdx.x<20')
    s=s.replace('(&out,64)','(&out,160)').replace('(out,0,64)','(out,0,160)').replace('double v[8]','double v[20]').replace('(v,out,64','(v,out,160')
    s=s.replace('%.6g\\n','%.6g').replace(');fflush(stdout);','); for(int ix=8;ix<20;ix++)printf(" %.14g",v[ix]);puts("");fflush(stdout);')
 else:
    s=s.replace('double E50=0','double val[20]={};double E50=0').replace('rad:','rad:')
    s=s.replace('%.5g\\n','%.5g').replace(');fflush(stdout);','); for(int ix=8;ix<20;ix++)printf(" %.14g",val[ix]);puts("");fflush(stdout);')
    s=s.replace('#ifdef _OPENMP','#if 0')
 Path('charge.cu' if gpu else 'charge.cpp').write_text(s)
