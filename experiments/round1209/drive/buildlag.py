from pathlib import Path
s=Path('drive.cpp').read_text().replace('double Om=', '''FILE *ref=argc>9?fopen(argv[9],"r"):nullptr;
 vector<double> lagV(1000),lagC(1000);
 double where=0;
 double Om=''')
s=s.replace('double dW=0','double localP=0,dW=0')
s=s.replace('P-=.5*p[a]*','double pm=-.5*p[a]*').replace('])/h;\n    }\n   }\n   if(rec){', '''])/h;
     P+=pm;
     if(!ref)localP+=pm*(.5+.5*cos(M_PI*clamp((abs(x[i]-where)-12)/6,0.,1.)));
    }
   }
   if(rec){''')
s=s.replace('for(double pos:{xe,xq}){','''if(ref){
     if(fscanf(ref,"%lf",&where)!=1)abort();
   }else{
     double e=0,d=0;
     for(int i=0;i<n;i++){
       double w=.5+.5*cos(M_PI*clamp((abs(x[i]-where)-12)/6,0.,1.));
       d+=w*dens[i]*x[i];e+=w*dens[i];
     }
     int r=lround(4*t);lagV[r]=B*localP/e;lagC[r]=d/e;
     printf(" %.16g %.16g",lagV[r],lagC[r]);
   }
   for(double pos:{where}){''')
s=s.replace('puts("");','''puts("");
   int r=lround(4*t)-128;
   if(r>=0&&!ref)where+=.25*clamp(lagV[r]+(lagC[r]+32*lagV[r]-where)/16,-.4*sqrt(B),.4*sqrt(B));''')
assert 'localP+=pm' in s
Path('lag.cpp').write_text(s)
