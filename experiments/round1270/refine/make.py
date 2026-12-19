from pathlib import Path
s=Path('../../round1267/scale/scale.cu').read_text()
s=s.replace('double dt,int first','double dt,int first,double ih2').replace('Z acc=lap-f','Z acc=lap*ih2-f').replace('dt,t==0)','dt,t==0,1./(dr*dr))')
s=s.replace('peak[h]=isfinite(t)?','peak[h]=isfinite(t)&&isfinite(peak[h])?')
s=s.replace('int N=atoi','double dr=atof(argv[4]); int N=atoi').replace('R=T+701,seed=atoi(argv[4]),B=96','R=lround((T+700)/dr)+1,B=4')
s=s[:s.index(' std::mt19937')] + ''' int divs[4]={1,2,64,128};
 std::vector<Z> x(B*L),v(B*L);double init[4]={},pk[4],signed_total[4];
 for(int h=0;h<B;h++){
  double A=.009208151015845567/divs[h];
  for(int r=1;r<R-2;r++){
   int i=h*L+r*(K+1)+1;double f=A*.5*r*exp(-.5*r*r*dr*dr/4900.);
   x[i]={f,0};v[i]={0,-f*sqrt(m[1])};init[h]+=sqrt(m[1])*f*f;
  }
 }
''' + s[s.index(' Z *a,*b,*g;'):]
s=s[:s.index('   for(int h=0;h<B;h++){if')] + r'''   CK(cudaMemcpy(signed_total,tot,sizeof(pk),cudaMemcpyDeviceToHost));
   for(int h=0;h<B;h++){
    if(!isfinite(pk[h]))return 2;
    printf("%d %d %.8g %.8g %d %.17g %.17g\n",N,int(round(t*dt)),dt,dr,divs[h],pk[h]/init[h],signed_total[h]/init[h]);
   }
   fflush(stdout);
  }
 }
}
'''
Path('refine.cu').write_text(s)
