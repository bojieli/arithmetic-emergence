from pathlib import Path
s=Path('source.cpp').read_text()
s=s.replace('double U=0,qr','double eta=atof(argv[11]),U2=0,U=0,qr')
s=s.replace('acc[a]=coeff*(1+u[a])*(du[l]+du[r]-2*du[j])/16;', '''double lap1=du[l]+du[r]-2*du[j],lap2=du[(j+2)%5]+du[(j+3)%5]-2*du[j];
    acc[a]=(1+u[a])*(coeff*lap1-weight[i]*s*eta*(lap2-lap1))/16;
    U2+=(du[j]-du[(j+2)%5])*(du[j]-du[(j+2)%5])/64;''')
s=s.replace('dens[i]+=U*coeff;', 'dens[i]+=U*coeff-weight[i]*s*eta*(U2-U);')
s=s.replace('dW-=weight','U+=eta*(U2-U);dW-=weight')
s=s.replace('if(rec)fill(dens.begin(),dens.end(),0.);','double m1=0,m2=0,w1=0,w2=0; if(rec)fill(dens.begin(),dens.end(),0.);')
s=s.replace('dens[i]+=U*coeff','''double q2=0;
    for(int j=0;j<5;j++)q2+=u[i+j*n]*u[i+j*n];
    double dc=0;for(int j=0;j<5;j++)dc+=u[i+j*n];
    q2=(5*q2-dc*dc)/2-q;
    w1+=q;w2+=q2;m1+=q*x[i];m2+=q2*x[i];
    dens[i]+=U*coeff''')
s=s.replace('puts("");','printf(" %.16g %.16g\\n",m1/w1,m2/w2);')
Path('couple.cpp').write_text(s)
