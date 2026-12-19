from pathlib import Path
s=Path('medium.cpp').read_text()
s=s.replace('Zout(N);','Zout(N),J(N);').replace('v(N),z(N);','v(N),z(N),j(N);').replace('%.17g %.17g\\n",t-t0,read(U','%.17g %.17g %.17g\\n",t-t0,read(U').replace('read(Zout,t));','read(Zout,t),read(J,t));')
s=s.replace('b[i]=g;v[i]=m;z[i]=l;','b[i]=g;v[i]=m;z[i]=l;j[i]=-3*S[i]*W[i]*g;')
s=s.replace('update(Zout,i,f,P(z,i));','update(Zout,i,f,P(z,i));update(J,i,f,P(j,i));').replace('Zout.next();','Zout.next();J.next();')
Path('corrected.cpp').write_text(s)
