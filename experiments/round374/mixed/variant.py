from pathlib import Path
s=Path('motion.cu').read_text()
s=s.replace('free_mode?T(1):V(t)','free_mode?t:t+T(.5)*t*t')
s=s.replace('T a=q[i],g=v[i],sum=0,grad=0;', 'T a=q[i],g=1,sum=0,grad=0;')
s=s.replace('vp=v[s],vm=v[t]','vp=1,vm=1')
i=s.index(' T lambda=lap');j=s.index(' T t=bc==1?',i)
s=s[:i]+''' T lambda=lap(v,x,y,z,w,N,i);
 Rows G=rows(q,v,i,x,y,w,N);
 T f=(linear?T(1):1+a)*lambda+G.f;
 T shift=1;
'''+s[j:]
s=s.replace('pavg*pavg+a*lambda+g*G.b','pavg*pavg+g*lambda+G.b')
i=s.index(' T b=dt*pu;');j=s.index('constexpr int NS=',i)
s=s[:i]+''' T out=a+dt*pu;
 qq[i]=out;pp[i]=pu;vv[i]=linear?out:out+T(.5)*out*out;
}
'''+s[j:]
s=s.replace('double Q=free_mode?h:Fpt(h*5)*.2;', 'double Q=h; if(q[i]<=-1)a.u[26]+=1;if(q[i]>.65)a.u[27]+=1;')
s=s.replace('double t=tanh(av),om=free_mode?m:m*exp(t+.5*t*t);','double om=free_mode?m:m*fmax(1.e-6,abs(1+av));')
s=s.replace("a.u[26]=r>=3*R?A:0;a.u[27]=A*A;","")
assert 'vp=1,vm=1' in s and s.count('a.u[26]')==1
Path('vary.cu').write_text(s)
s=s.replace('__constant__ double dprof','__constant__ double sep,leftAmp;\n__constant__ double dprof')
s=s.replace(' CK(cudaMemcpyToSymbol(dprof',' double dist=atof(argv[15]),weight=atof(argv[16]);CK(cudaMemcpyToSymbol(sep,&dist,8));CK(cudaMemcpyToSymbol(leftAmp,&weight,8));\n CK(cudaMemcpyToSymbol(dprof')
i=s.index(' double rr=sqrt');j=s.index(' double ang=',i)
s=s[:i]+''' double m=dprof[0],s=0;
 double rr=sqrt(dx*dx+dy*dy+(dw-sep/2)*(dw-sep/2));
 double rl=sqrt(dx*dx+dy*dy+(dw+sep/2)*(dw+sep/2));
 double a=amp*(psi(rr,pr)+leftAmp*psi(rl,pr))*sqrt(10/m)*dprof[3+x%5];
'''+s[j:]
i=s.index('  if(side){',s.index('a.u[63]'))
s=s[:i]+'''  for(int b0=0;b0<2;b0++){
    double off=dw-(b0?-sep:sep)/2;
    for(int a0=0;a0<2;a0++){
     int l=4*(2*b0+a0);
     if(dx*dx+dy*dy+off*off<=(2.+a0)*(2.+a0)*R*R){
       a.u[l]=ac;a.u[l+1]=ac*off;a.u[l+2]=u1;a.u[l+3]=u1*off;
     }else{a.u[l]=0;a.u[l+1]=0;a.u[l+2]=0;a.u[l+3]=0;}
    }
  }
'''+s[i:]
s=s.replace('   int side=4*R','   printf("%.10g",k*dt);for(double x:h.u)printf(" %.14g",x);printf("\\n");fflush(stdout);\n   if(false){int side=4*R').replace('if(limit&&time(nullptr)>begin+limit)return 4;', 'if(limit&&time(nullptr)>begin+limit)return 4;}')
Path('vary.cu').write_text(s)
s=s.replace('  for(int b0=0;', '''  a.u[16]=energy;
  a.u[17]=0;a.u[18]=0;a.u[19]=0;a.u[20]=0;
  for(int dz=0;dz<5;dz++){
   int id=idx(x,y,dz,w,N);
   double mom=(first?p[id]:.5*(p[id]+pp[id]));
   double px=-mom*(q[id-w+wrap(w+1,N)]-q[id-w+wrap(w-1,N)])*.1;
   a.u[17]+=px;
   a.u[18]+=px*(dw>0?1:dw==0?.5:0);
   if(dx*dx+dy*dy+(dw-sep/2)*(dw-sep/2)<=9*R*R)a.u[19]+=px;
   if(dx*dx+dy*dy+(dw+sep/2)*(dw+sep/2)<=9*R*R)a.u[20]+=px;
  }
  for(int b0=0;''')
assert 'a.u[16]=energy' in s
Path('vary.cu').write_text(s)
# Second branch has the same radial shape at fixed R, normalization proportional to m^(-3/2).
s=s.replace('double a=amp*(psi(rr,pr)+leftAmp*psi(rl,pr))*sqrt(10/m)*dprof[3+x%5];','''double a=amp*psi(rr,pr)*sqrt(10/m)*dprof[3+x%5];
 double m2=.4156269377774533;
 double a2=leftAmp*psi(rl,pr)*pow(m/m2,1.5)*sqrt(10/m2)*(x%5?.2628655560595668:.85065080835204);''')
s=s.replace('T t=seed*s+qr;', 'T t=qr+a2*cs[(2*z)%5];').replace('p[i]=m*ratio*qi;', 'p[i]=m*ratio*qi+m2*a2*sn[(2*z)%5];')
s=s.replace('    double off=dw-', '''    double om2=.4156269377774533*om/m;
    double obs=b0?om2*(cs2*cs2+ct*ct)+(ur*ur+ui*ui)/om2:ac;
    double charge=b0?u2:u1;
    double off=dw-''').replace('a.u[l]=ac;a.u[l+1]=ac*off;a.u[l+2]=u1;a.u[l+3]=u1*off;', 'a.u[l]=obs;a.u[l+1]=obs*off;a.u[l+2]=charge;a.u[l+3]=charge*off;')
assert 'double a2=' in s and 'a.u[l]=obs' in s and 'p[i]=m*ratio*qi+m2' in s
Path('vary.cu').write_text(s)
