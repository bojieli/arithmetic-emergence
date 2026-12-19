from pathlib import Path
s=Path('wave.cpp').read_text()
s=s.replace('for(int t=0;', '''double c[p][p],s[p][p];
 for(int n=0;n<=p/2;n++)for(int z=0;z<p;z++){
   c[n][z]=cos(2*M_PI*n*z/p);
   s[n][z]=sin(2*M_PI*n*z/p);
 }
 for(int t=0;''')
s=s.replace('if(t%lround(.4/dt)==0){','''if(t%lround(.1/dt)==0){
    printf("%.5f %.15g",t*dt,F);
    for(int n=0;n<=p/2;n++){
       double current=0;
       for(int x=0;x<p;x++){
         double vc=0,vs=0,xc=0,xs=0;
         for(int z=0;z<p;z++){
            int k=cut*B+x*p+z;
            double d=derivative(k,cut);
            vc+=v[k]*c[n][z];vs+=v[k]*s[n][z];xc+=d*c[n][z];xs+=d*s[n][z];
         }
         current-=C*(vc*xc+vs*xs)*(n?2:1)/p;
       }
       printf(" %.15g",current);
    }
    printf(" %.15g\\n",q);
    }
    if(false){''')
Path('channels.cpp').write_text(s)
