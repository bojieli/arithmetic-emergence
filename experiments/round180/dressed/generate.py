from pathlib import Path
base=Path('../../round150/universality/spectral')
s=(base/'config.py').read_text().replace('../../../round119','../../round119').replace('../motion','../../round150/universality/motion').replace("('original','spectral')","('constant','local')").replace("if actual and key=='spectral':","if True:").replace("Path(key+'.log')","Path('../../round150/universality/spectral/spectral.log')").replace("int(key=='spectral')","1+int(key=='local')")
Path('config.py').write_text(s)
s=(base/'model.cu').read_text().replace('double2*old,int t){','double2*old,int t,const double*B,double gamma,int mode){')
s=s.replace(' old[i]=cadd2',r'''
 if(mode){
  double phi=6.612578568528557e-05;
  bool local=SPECTRAL==2 && mode!=4;
  double bi=local?B[i]:phi/sqrt(1.+phi*phi);
  double2 d=make_double2(0.,0.);
  #pragma unroll
  for(int h=0;h<4;h++){
   int r=h==0?1:h==1?-1:h==2?4:-4;
   double wgt=(h<2?.8:.2)*K;
   int j=alongX(x+r,y,w),k=i+M*(wrap(y+r)-y),m=i+M*n*(wrap(w+r)-w);
   double2 phase=(h==0||h==3)?a:b;
   d=cadd2(d,mul(wgt*(bi+(local?B[j]:bi)),cadd2(v[i],mul(-1.,v[j]))));
   d=cadd2(d,mul(wgt*(bi+(local?B[k]:bi)),cadd2(v[i],mul(-1.,cmul(phase,v[k])))));
   d=cadd2(d,mul(wgt*(bi+(local?B[m]:bi)),cadd2(v[i],mul(-1.,v[m]))));
  }
  s=cadd2(s,mul(gamma,d));
 }
 old[i]=cadd2''')
s=s.replace('clenshaw<<<NB,BS>>>(f,v,old,t);','clenshaw<<<NB,BS>>>(f,v,old,t,S,gamma,mode);')
s=s[:s.index('   if(prev_r!=r')] + '''   if(sign>0){
    edgeFirst<<<NB,BS>>>(sq,lap,S,delta);
    double y=response(momentum0);
    if(!isfinite(y)||fabs(y-speed)>1.e-4)return 12;
    fprintf(stderr,"prepV %d %d %.17g %.17g %.17g\\n",mode,r,speed,momentum0,y);
   }
''' +s[s.index('  }\n  OK(cudaMemset(output,0,host.size()'):]
Path('model.cu').write_text(s)
