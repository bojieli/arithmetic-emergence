s=open('evolve.cpp').read().replace('1100/h','3500/h').replace('800/dt','3200/dt').replace('if(mode){','if(mode==1){')
i=s.index('   for(int j=0;j<B;j++){\n    int k=o+j;')
s=s[:i]+'''   if(mode==2){
    V[i]=0;
    for(int j=0;j<B;j++){
     int a=j/5,z=j%5;
     g[j]=(4*x[j]-x[(j+5)%25]-x[(j+20)%25]-x[5*a+(z+a)%5]-x[5*a+(z+5-a)%5])/8;
     V[i]+=.5*g[j]*x[j];
    }
   }
'''+s[i:]
s=s.replace('double e=0,err=0,norm=0,r1=0,cr=0,ci=0;', 'double e=0,norm=0,r1=0,cr=0,ci=0,Nq=0;')
s=s.replace('double mean=0;','''double deriv=0;
     for(int z=0;z<5;z++){
      double arg=2*M_PI*(j%5-z)/5;
      deriv+=x[j-j%5+z]*(sin(arg)+2*sin(2*arg))/5;
     }
     Nq+=w*deriv*v[k]/r;
     double mean=0;''')
s=s.replace('err+=w*pow(x[j]-ref,2);','').replace('cr+=w*x[j]*(q[k]-mean);ci+=w*x[j]*p[k]/om;', 'if(i==lround(5/h)){cr+=x[j]*(q[k]-mean);ci+=x[j]*p[k]/om;}')
s=s.replace('    }\n   }\n   printf','    }\n    if(i==lround(40/h))printf("%.12g %.12g ",(e-h/3*4*M_PI*r*r/25*V[i])/E,Nq);\n   }\n   printf').replace('sqrt(err/norm)','Nq')
# integrate the endpoint with weight one for the entire radial density
s=s.replace('double r=i*h,w=', 'double prevE=e,prevN=Nq;double r=i*h,w=').replace('(e-h/3*4*M_PI*r*r/25*V[i])/E,Nq','(e+prevE)/(2*E),(Nq+prevN)/2')
open('cloud.cpp','w').write(s)
