from pathlib import Path
p=Path('original.cu').read_text().replace('double scale;','double scale,gamma,strength;')
p=p.replace('f[32]','f[40]').replace('k<32;k++','k<40;k++').replace('j<32;j++){\n  double t=reduce(row.f[j]);','j<40;j++){\n  double t=reduce(row.f[j]);')
p=p.replace('__global__ void observe(',Path('gradient.inc').read_text()+'__global__ void observe(')
p=p.replace('int tick,Row*part){','int tick,Row*part,const double*phi){')
p=p.replace('POT=0.,GW=0.,GX=0.;','POT=0.,GW=0.,GX=0.,FILTER=0.,nom=0.,nomx=0.;')
p=p.replace('   POT=P*P;','   nom=P*c.strength;')
p=p.replace('double g=d>0?2*P*((','double g=d>0?c.strength*((')
p=p.replace('   GX=g*xx;GW=g*ww;', '''   nomx=g*xx;
   int l=x-c.bx,a=w-c.bw;
   POT=phi[idx(l,y,a,m)];
   GX=(phi[idx(l+1,y,a,m)]-phi[idx(l-1,y,a,m)])/.4;
   GW=(phi[idx(l,y,a+1,m)]-phi[idx(l,y,a-1,m)])/.4;
   FILTER=.5*POT;
   for(int o=-5;o<=5;o+=(o==-5?4:o==-1?2:4)){
    FILTER+=(abs(o)==1?K:1.)*(phi[idx(l+o,y,a,m)]+phi[idx(l,y+o,a,m)]+phi[idx(l,y,a+o,m)])/C;
   }''')
p=p.replace('t=row.f+16*','t=row.f+20*').replace('t[7]=J*GX;','t[7]=J*GX;t[16]=J*cos(X)*GX;t[17]=J*FILTER;t[18]=J*nom;t[19]=J*nomx;')
p=p.replace('  int n=c.n,m=n/2+1','  cin>>c.gamma>>c.strength;\n  int n=c.n,m=n/2+1')
p=p.replace('  double norm=0.;','''  double *b=nullptr,*T=nullptr,*a=nullptr,*cu=nullptr,*cp=nullptr,*cs=nullptr,*phi=nullptr;
  if(c.gamma!=0){
   OK(cudaMalloc(&b,8ULL*(N/5)));OK(cudaMalloc(&T,8ULL*N));OK(cudaMalloc(&a,8ULL*N));
  }
  if(c.j==0)for(double** v:{&cu,&cp,&cs,&phi})OK(cudaMalloc(v,8ULL*L));
  double norm=0.;''')
p=p[:p.index('  start<<<')]+'''  int blocks=(L+255)/256;
  auto initial=[&](double j,double*&x,double*&y,double*z){
   start<<<blocks,256>>>(n,c.bg,j,norm,c.scale,x,y,z);
   for(int t=-c.ramp-c.hold;t<0;t++){
    double level=t< -c.hold?.5-.5*cos(pi*(t+c.ramp+c.hold)/c.ramp):1.;
    relax<<<blocks,256>>>(n,x,y,z,level);swap(x,y);
   }
  };
  initial(c.j,bu,bp,bs);
  init<<<nb,256>>>(c,u,p,bu,bp,bs,src);
  if(c.j==0){initial(c.strength,bu,bp,bs);initial(-c.strength,cu,cp,cs);}
'''+p[p.index('  for(int t=0;t<=c.steps;t++){'):]
p=p.replace('    observe<<<nb,256>>>(c,u,p,t,part);','''    if(c.j==0)for(int off=0;off<8;off++){
     accumulate_field<<<blocks,256>>>(L,off,bu,cu,phi);
     relax<<<blocks,256>>>(n,bu,bp,bs,1.);swap(bu,bp);
     relax<<<blocks,256>>>(n,cu,cp,cs,1.);swap(cu,cp);
    }
    observe<<<nb,256>>>(c,u,p,t,part,phi);''')
p=p.replace('    evolve<false>','''    if(c.gamma!=0.){
     prepare<<<nb,256>>>(n,c.gamma,u,src,b,T,a);
     advance_coupled<<<nb,256>>>(n,c.gamma,u,p,b,T,a);
    }else evolve<false>''')
p=p.replace('  OK(cudaFree(part));','  for(double*v:{b,T,a,cu,cp,cs,phi})if(v)OK(cudaFree(v));\n  OK(cudaFree(part));')
Path('force.cu').write_text(p)
