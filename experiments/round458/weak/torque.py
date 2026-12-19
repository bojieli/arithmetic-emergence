from pathlib import Path
s=Path('weak.cpp').read_text()
s=s.replace('int last=lround','vector<double> local(L);int last=lround').replace('a[k]=(-l+16','local[k]=-r*g[j];a[k]=(-l+16',1)
s=s.replace('work I IF','work I IF T').replace('double IF=0','double IT=0,oldT=0;double IF=0')
s=s.replace('oldIF=IFnow;', '''oldIF=IFnow;
    double Tnow=0;
    for(int i=1;i<=cut;i++)Tnow+=current(i,&local[i*B]);
    Tnow*=C*h;
    if(t)IT+=dt*.5*(Tnow+oldT);
    oldT=Tnow;''')
s=s.replace('%.14g\\n",e,F,intF,work,C*h*I,IF','%.14g %.14g\\n",e,F,intF,work,C*h*I,IF,IT')
s=s.replace("for(int i=0;i<=N+1;i++)","for(int i=1;i<=N+1;i++)").replace("u[i*B+j]=env*cos(K*d);v[i*B+j]=env*(hypot(mass,K)*sin(K*d)+K/hypot(mass,K)*d/144*cos(K*d));","double theta=K*d+4*M_PI*j/5;u[i*B+j]=env*cos(theta);v[i*B+j]=env*(hypot(mass,K)*sin(theta)+K/hypot(mass,K)*d/144*cos(theta));")
Path('torque.cpp').write_text(s)
