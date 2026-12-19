from pathlib import Path
s=Path('base.cpp').read_text()
s=s.replace(' int links[25][4];',''' int links[25][4];
 Z rot[2][5];for(int m=0;m<2;m++)for(int z=0;z<5;z++)rot[m][z]=polar(.2,-tau*(m+1)*z/5.);
 using Pair=array<double,2>;
 using Field=array<Z,10>;
 vector<Field> U(N);
 Pair integrated{},half{},q0{},err{};
 double maxerr=0;''')
i=s.index('   if(j%D==0){')
y=s.index('   for(int i=0;i<N;i++)for(int x',i)
old=s[i:s.index('   if(j==48*5*D)break;',i)]
s=s[:i]+s[y:]
i=s.index('   for(int i=14;i<N-14;i++)for(int l=0;l<25;l++)u')
s=s[:i]+'''
   // Fourier state from positions before drift, and post-kick half-step momentum.
   // Each independent rotation is applied to every transverse x.
   for(int i=0;i<N;i++)for(int x=0;x<5;x++)for(int m=0;m<2;m++){
      Z f=0; for(int z=0;z<5;z++)f+=rot[m][z]*u[i][5*x+z];
      U[i][2*x+m]=f;
   }
   Pair flux{};
   for(int i=14;i<N-14;i++)for(int x=0;x<5;x++){
     double z=bs[i][x],k1=k*(1-.8*gam*(z+bs[i+1][x])),k4=-.2*k*gam*(z+bs[i+4][x]);
     for(int m=0;m<2;m++){
       int l=2*x+m;
       flux[m]+=imag(conj(U[i][l])*(k1*U[i+1][l]+4*k4*U[i+4][l]+5*h*U[i+5][l]));
     }
   }
   for(int m=0;m<2;m++){half[m]=dt*step*flux[m]; integrated[m]+=half[m];}
'''+old.replace('     observe(ua,j,1,cen/tot);observe(ub,j,2,cen/tot);','''
     Pair Q{},X{},M{};
     for(int i=0;i<N;i++){
       Pair local{};
       for(int x=0;x<5;x++)for(int m=0;m<2;m++){
         Z f=0;for(int z=0;z<5;z++)f+=rot[m][z]*p[i][5*x+z];
         local[m]-=imag(conj(U[i][2*x+m])*f);
       }
       for(int m=0;m<2;m++){Q[m]+=local[m];X[m]+=local[m]*(i-L)*dt;M[m]+=max(0.,-local[m]);}
     }
     for(int m=0;m<2;m++){
       if(!j)q0[m]=X[m]-integrated[m];
       err[m]=(X[m]-integrated[m]-q0[m])/Q[m];
       // Integer-time moment from centered momentum. First input has just a half kick.
       X[m]-=half[m]*(j?.5:1.);
     }
     double xm=(X[0]+X[1])/(Q[0]+Q[1]);
     cout<<(cen/tot-L)*dt<<" "<<xm;
     for(int m=0;m<2;m++)cout<<" "<<Q[m]<<" "<<X[m]/Q[m]<<" "<<M[m]/Q[m]<<" "<<err[m];
     cout<<"\\n";
     observe(ua,j,1,L+xm/dt);observe(ub,j,2,L+xm/dt);''')+'''   if(j==48*5*D)break;
'''+s[i:]
Path('wave.cpp').write_text(s)
