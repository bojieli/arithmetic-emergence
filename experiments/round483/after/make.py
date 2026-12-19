from pathlib import Path
s=Path('test.cpp').read_text()
p=s.index(' cout<<setprecision')
q=s.index(' for(int c=0;c<M;c++)for(int k=1;k<=n;k++){',p)
s=s[:p]+'''
 static double re[25][5],im[25][5];
 if(!t)for(int i=0;i<25;i++)for(int z=0;z<5;z++){re[i][z]=cos(2*p*z);im[i][z]=sin(2*p*z);}
 double out[103]={t*dt,sqrt(core*h/M),sqrt(whole*h/M)};
 for(int i=0;i<25;i++)for(int k=1;k<=lround(20/h);k++)for(int z=0;z<5;z++){
   double w=x[i*5+z][k];
   if(k==1){out[3+2*i]+=w*re[i][z];out[4+2*i]+=w*im[i][z];}
   out[53+2*i]+=w*r[k]*re[i][z];out[54+2*i]+=w*r[k]*im[i][z];
 }
 fwrite(out,8,103,stdout);
 if(!(t%lround(100/dt)))fflush(stdout);
 }
 '''+s[q:]
s=s.replace('cout<<"t core whole ucore\\n";','')
Path('clock.cpp').write_text(s)
