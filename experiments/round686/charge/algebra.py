from pathlib import Path
s=Path('modified.cpp').read_text().replace('int every=lround(2/dt);','int every=1;')
s=s.replace('double z[3][11]={},lowest=1;', 'double z[3][17]={},lowest=1;')
s=s.replace('       for(int i=1;i<n;i++){\n          double R=i*h;', '''       double vs[256]={},as[256]={};
       for(int i=1;i<n;i++){
          double R=i*h;''')
s=s.replace('if(read&&R<=220){','if(read&&R<=230){').replace('double dr=(8*', 'vs[i]=p;as[i]=acc;double dr=(8*')
s=s.replace('    if(read){\n       for(int l=0;l<3;l++){printf', '''    if(read){
       for(int l=0;l<3;l++){printf''')
s=s.replace('       }\n    }\n    if(read){', '''       }
       if(read){
        for(int i=1;i*h<=200;i++){
          double R=i*h;
          auto T=[&](const double* u){return R*(8*(u[i+1]-u[i-1])+(i==1?-u[i]:u[i-2])-u[i+2])/(12*h);};
          double vx=vs[i],ac=as[i],TU=T(x),TV=T(vs),TA=T(as);
          for(int l=0;l<3;l++){
            double r=80+40*l;
            double a0=clamp((r+40-R)/80,0.,1.),a2=a0*a0,a4=a2*a2;
            double chi=(4*pi*h/C)*a4*a0*(126+a0*(-420+a0*(540+a0*(-315+70*a0))));
            auto s=z[l];
            s[10]-=chi*(ac*TU+vx*TV);
            s[11]-=chi*ac*TA*dt*dt/4;
            s[12]-=chi*(ac*TV+vx*TA)*dt*dt/4;
            s[13]-=chi*vx*TU;
          }
        }
       }
    }
    if(read){''')
s=s.replace('k<10','k<14').replace('L min','L body extra endpoint D2 min')
Path('exact.cpp').write_text(s)
