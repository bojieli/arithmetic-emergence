from pathlib import Path
s=Path('oscillator.cpp').read_text()
s=s.replace('double p=gammas[k-4]*gammas[k-4];Field q;Profile w;','double p=gammas[k-4]*gammas[k-4];Field q;Profile w,diff;')
s=s.replace('q[i]=free[i]+p*u[0][k][i];','q[i]=u[0][0][i]+p*u[0][k][i];')
s=s.replace('    w[i]=.5*inv*s[i]', '''    double a=sqrt(1+m),b=sqrt(1+eta*eta*m);
    diff[i]=-.5*inv*pow(s[i],3)*(1/(a*(a+1))+pow(eta,5)/(b*(b+1)));
    w[i]=.5*inv*s[i]''').replace('   drive(v[1][k],q,w);','   drive(v[1][k],q,w);drive(v[1][k],free,diff);')
s=s.replace('double stop=min((i+1)*dt,ends[z])','double stop=min(t+dt/SUB,min((i+1)*dt,ends[z]))')
Path('remainder.cpp').write_text(s)
Path('direct.cpp').write_text(Path('oscillator.cpp').read_text().replace('double stop=min((i+1)*dt,ends[z])','double stop=min(t+dt/SUB,min((i+1)*dt,ends[z]))'))
