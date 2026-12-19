from pathlib import Path
p=Path('packet.cu').read_text()
p=p.replace('struct Config{','struct Law{double scale,r,delta,ga,gb;int square;};\n__constant__ Law law;\nstruct Config{')
p=p.replace('return 2*u-p+.04*a;','return 2*u-p+law.delta*law.delta*a;')
p=p.replace('B[0]=B[1]=A;','B[1]=A;B[0]=A+.5*law.delta*(law.delta-dt)*acc(A,-12*(1+K)*A);')
p=p.replace('.16*(im*rp-r*ip)/dt','.16*(im*rp-r*ip)/law.delta')
p=p.replace('prev[i+k]=advance(u[i+k],prev[i+k],acc(u[i+k],lap[i+k])+gam*S*Lw);','''double f=acc(u[i+k],lap[i+k])+law.gb*S*Lw;
    if(law.r>0)prev[i+k]=u[i+k]+law.r*(prev[i+k]-u[i+k])+law.scale*f;
    else prev[i+k]=2*u[i+k]-prev[i+k]+law.scale*f;''')
p=p.replace('prev[i]+=.04*gam*(m-lm/C0+ls);','prev[i]+=law.scale*(law.ga*(m-lm/C0)+law.gb*ls);')
a=p.index('__global__ void finish')
p=p[:a]+'''__global__ void squareupdate(Config c,const double*u,double*prev,const double*lap,const double*SW,double*M,double gam){
 int j=blockIdx.x*256+threadIdx.x;if(j>=c.m*c.m*c.n)return;
 int i=5*j;
 double U=mean5(u+i),S=U+mean5(lap+i)/C0,v=0;
 for(int k=0;k<5;k++){
   int o[12];edges(i+k,c.m,c.n,o);
   double ls=0,x=SW[i+k];
   #pragma unroll
   for(int t=0;t<12;t++)ls+=(t<6?K:1.)*(x-SW[i+k+o[t]]);
   v+=(u[i+k]-U)*ls;
   prev[i+k]-=law.scale*gam*gam*S*ls;
 }
 M[j]-=gam*.2*v;
}
'''+p[a:]
# Replace the RMS S channel with curvature witness, clamped at zero.
p=p.replace('row.f[3]=S*S;','''double t1=-100,t2=-100;
  for(int k=0;k<5;k++){
    double dval=-.8+.1*log(fmax(1.e-100,u[i+k]*u[i+k]));
    if(dval>t1){t2=t1;t1=dval;}else t2=fmax(dval,t2);
  }
  double factor=law.square?(1-law.gb*S)*(1-law.gb*S):1.-2*law.gb*S;
  row.f[3]=fmax(0.,.5*(t1+t2-C0*factor));''')
p=p.replace('k<4?reduce(row','k<3?reduce(row').replace('k<4?v+parts','k<3?v+parts').replace('k<4?reduce(v)','k<3?reduce(v)').replace('k<4?neutralrow','k<3?neutralrow').replace('k<4?(N/5)','k<3?(N/5)')
p=p.replace('Config c;int id;double gam;', 'Config c;int id,divisor,variant;double gam;').replace('cin>>id>>gam>>','cin>>id>>gam>>divisor>>variant>>')
p=p.replace('  vacuum<<<1,1>>>','''  double d=dt/divisor;
  Law law0{d*d,0,d,variant==2?0.:gam,variant==1?0.:gam,variant==3};
  OK(cudaMemcpyToSymbol(law,&law0,sizeof(Law)));
  vacuum<<<1,1>>>''')
p=p.replace('  vector<Row> y(c.n),R(c.n);','''  if(divisor!=1){
    Law lp=law0;lp.scale=.5*d*(d-dt);lp.r=d/dt;
    OK(cudaMemcpyToSymbol(law,&lp,sizeof(Law)));
    prepare<<<(N+255)/256,256>>>(c,u,lap);
    fields<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
    if(variant==3)squareupdate<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);
    if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);
    OK(cudaMemcpyToSymbol(law,&law0,sizeof(Law)));
  }
  vector<Row> y(c.n),R(c.n);''')
p=p.replace('   if(t<=128||t%8==0||t==c.steps){','   if(c.steps<=640||t<=128||t%8==0||t==c.steps){')
p=p.replace('   if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);\n   swap','   if(variant==3)squareupdate<<<(N/5+255)/256,256>>>(c,u,p,lap,SW,M,gam);\n   if(gam!=0.)finish<<<(N+255)/256,256>>>(c,p,SW,M,gam);\n   swap')
# Preserve .04 at original step for exact replay.
p=p.replace('law.delta*law.delta*a','(law.delta==.2?.04:law.delta*law.delta)*a').replace('Law law0{d*d,','Law law0{divisor==1?.04:d*d,')
Path('control.cu').write_text(p)
s=Path('gpu.py').read_text().split('def jobs():')[0]
s=s.replace('packet.cu','control.cu').replace("row,c['gamma'],c['m']","row,c['gamma'],c['divisor'],c['variant'],c['m']")
s=s.replace("if Path(name+'.txt').exists():","if Path(name+'.txt').exists() or Path(name+'.part').exists():")
s=s.replace('if t%64==0 or float(x[-3])>1.e6','if t%128==0 or x[0]==\'failed\' or float(x[-3])>1.e6')
s+='''def controls(divisor):
    data={}
    for variant,signs in ((0,(1,-1,0)),(1,(1,-1)),(2,(1,-1)),(3,(1,-1))):
        if divisor in (2,8) and variant:continue
        for sign in signs:
            c=config(0,.001*sign,2,80*divisor)
            c.update(divisor=divisor,variant=variant)
            data[f'test{variant}_{sign}_{divisor}']=c
    return data
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','control.sha256'],check=True)
    for j in map(int,sys.argv[1:]):launch(controls(j))
'''
Path('cgpu.py').write_text(s)
