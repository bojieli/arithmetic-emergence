from pathlib import Path
for r in [1,2]:
 s=Path(f's{r}/sym{r}.cu').read_text()
 i=s.index('   a.u[16]=r<=2*R?bc:0;')
 s=s[:i]+'''   for(int j=0;j<2;j++){
      double L=j==0?2*R:1.5*R,taper=fmax(0.,1-r2/(L*L));
      a.u[17+2*j]=taper*taper*energy;
      a.u[18+2*j]=taper*taper*energy*delta;
   }
'''+s[i:]
 a=s.index('   measure<<<n2')
 b=s.index('   printf("%.10g"',a)
 read=s[a:b]
 c=s.index('printf("\\n");fflush(stdout);',b)
 s=s[:c]+'''
   double initial=center;
   for(int window=0;window<2;window++){
     center=initial;
     for(int it=0;it<=32;it++){
'''+read+'''
       double den=extra.u[17+2*window],delta=extra.u[18+2*window]/den;
       if(!(den>0)||!isfinite(delta))return 8;
       if(fabs(delta)<1.e-5||it==32){
          printf(" %.14g %.14g %d",center,delta,it);
          for(int l=0;l<17;l++)printf(" %.14g",extra.u[l]);
          break;
       }
       center+=delta;
     }
   }
   '''+s[c:]
 Path(f's{r}/core.cu').write_text(s)
