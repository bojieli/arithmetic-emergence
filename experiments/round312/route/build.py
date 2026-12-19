from pathlib import Path
p=Path('original.cu').read_text().replace('nrec=20','nrec=24')
p=p.replace('int mode,int sign,int offset){','int mode,int sign,int offset,int route,double omega,double vg){')
p=p.replace('if(mode==1){a[i]+=z;p[i]+=z;}','''double h=.2*route/d;
 double prior=route==0?z:.0002*sign*cos(.2*w/d+omega*h)*envelope(fabs(.2*w/d+vg*h)/3)*envelope(sqrt(double(x*x+y*y))/(30*d));
 if(mode==1){a[i]+=z;p[i]+=prior;}''').replace('a[i]=p[i]=z;u[i]','a[i]=z;p[i]=prior;u[i]')
p=p.replace('for(int j=0;j<2;j++){','''double pos=.25*(dt-dw)*(dt-dw),neg=.25*(dt+dw)*(dt+dw);
  accum[20]+=pos;accum[21]+=neg;accum[22]+=X*pos;accum[23]+=X*neg;
  for(int j=0;j<2;j++){''')
p=p.replace('size_t avail,total;','double omega,vg;if(scanf("%lf%lf",&omega,&vg)!=2)return 1;\n size_t avail,total;')
p=p.replace('int id,mode,sign;if(scanf("%d%d%d",&id,&mode,&sign)!=3)','int id,mode,sign,route;if(scanf("%d%d%d%d",&id,&mode,&sign,&route)!=4)').replace('mode,sign,id);','mode,sign,id,route,omega,vg);').replace('trial %d %d %d\\n",id,mode,sign','trial %d %d %d %d\\n",id,mode,sign,route')
Path('model.cu').write_text(p)
