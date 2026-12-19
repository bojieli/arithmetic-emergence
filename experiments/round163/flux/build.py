from pathlib import Path
R=Path('../../round133/packet/free/matrix')
a=(R/'free.cu').read_text()
def rep(x,y):
    global a
    assert x in a,x
    a=a.replace(x,y)
rep('double sv,source','double mix,sw,sv,source')
rep('>>c.sv){','>>c.sv>>c.mix>>c.sw){')
rep('if(!r){z.x=', '''if(!probe){
    double left=sqrt(.5*(1.+c.mix)),right=sqrt(.5*(1.-c.mix));
    double g0=scale*exp(-.5*pow(W/c.sw,2));
    u=g0*(left*co+right*si);v=g0*(left*si+right*co);
    y=u*q.a-v*q.b;g=u*q.b+v*q.a;
  }
  if(!r){z.x=''')
rep('struct Long{double a[40];};','''struct Long{double a[45];};
__global__ void templatefield(Config c,History source,History ref){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=c.M*c.W)return;
 int x=i%c.M,w=i/c.M;
 double g=ref.m[i]-lap(c,ref.m,i,x,w)/C;
 ref.s[i]={g,g,0.,0.};
 ref.force[i]=.5*gamma0*norm(source.u[i]);
}''')
rep('for(int j=0;j<40;j++)','for(int j=0;j<45;j++)')
rep('o.a[39]=joint.m[i]-probe.m[i]-source.m[i];','''o.a[39]=joint.m[i]-probe.m[i]-source.m[i];
  int r=1-c.probe;
  V src=select(source.u[i],r),prev=select(source.p[i],r);
  int wp=neighbor(i,x,w,5,2,c.M,c.W),wm=neighbor(i,x,w,5,3,c.M,c.W);
  V dz=scale2(.5*c.n,minus2(select(source.u[wp],r),select(source.u[wm],r)));
  o.a[40]=dot2(dz,prev)/c.h;
  o.a[41]=dot2(src,src);
  double dd[3]={};
  for(int j=0;j<3;j++){
    int d=j==0?1:j==1?4:5;
    dd[j]=2*(1-cos(2*pi*(r+1)*(x%5)*d/5))*o.a[41];
    for(int h=0;h<4;h++){
      V z=minus2(src,select(source.u[neighbor(i,x,w,d,h,c.M,c.W)],r));
      dd[j]+=.5*dot2(z,z);
    }
  }
  o.a[42]=c.K*(.8*dd[0]+.2*dd[1]);
  o.a[43]=c.K*dd[0]+c.H*dd[2];
  o.a[44]=dot2(prev,prev);
''')
rep('History a[3]; Short *tmp,*records;', 'History a[3],ref={}; Short *tmp,*records,*extra;')
rep('for(int t=0;t<=steps;t++){','''OK(cudaMalloc(&extra,(steps+1)*sizeof(Short)));
  OK(cudaMalloc(&ref.s,sizeof(Z)*N));
  for(double**p:{&ref.m,&ref.prev,&ref.force}){OK(cudaMalloc(p,8ULL*N));OK(cudaMemset(*p,0,8ULL*N));}
  for(int t=0;t<=steps;t++){''')
rep('if(t%(4*c.n)==0){','''templatefield<<<nb,256>>>(c,a[1],ref);
   if(c.full)forecast<true><<<nb,256>>>(c,a[0],ref,tmp);
   else forecast<false><<<nb,256>>>(c,a[0],ref,tmp);
   collapse<4><<<1,256>>>(nb,tmp,extra+t);
   if(t%(4*c.n)==0){''')
rep('collapse<40>','collapse<45>')
rep('if(t==steps)break;','''if(t==steps)break;
   neutral<<<nb,256>>>(c,f[t%4],ref.m,ref.prev,ref.force);
   swap(ref.m,ref.prev);''')
rep('vector<Short> y(steps+1);','vector<Short> y(steps+1),a2(steps+1);OK(cudaMemcpy(a2.data(),extra,(steps+1)*sizeof(Short),cudaMemcpyDeviceToHost));')
rep('if(i%(4*c.n)==0){','''for(double t:a2[i].a)cout<<" "<<t;
   if(i%(4*c.n)==0){''')
rep('OK(cudaFree(peaks));','''for(double*p:{ref.m,ref.prev,ref.force})OK(cudaFree(p));
  OK(cudaFree(extra));OK(cudaFree(ref.s));
  OK(cudaFree(peaks));''')
Path('free.cu').write_text(a)
s=(R/'acquire.py').read_text().replace('r133matrix','r163flux').replace("c['sv'],*","c['sv'],c['current'],c['sw'],*").replace('2026,12,13,22,37','2026,12,14,0,25')
Path('acquire.py').write_text(s)
s=(R/'one.py').read_text().replace('    step=c', '    d=[r[:6]+r[10:56] for r in d]\n    step=c')
Path('one.py').write_text(s)
