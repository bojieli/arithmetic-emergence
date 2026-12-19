import numpy as np
from pathlib import Path
s=Path('../memory/bit.cpp').read_text()
s=s.replace('int bit,int mode','int bit,int mode').replace(' int n=round',' double m1=sqrt(m*m+(2-2*cos(2*M_PI/25))/8),B=mode==3?m/m1:1;\n int n=round')
s=s.replace('double s=A*exp','double s=B*A*exp')
s=s.replace('2+a[i]','2*B+a[i]').replace('1+p[i]','B+p[i]')
s=s.replace('double J=0,Q=0,E=0,I=0,S=0;', 'double J=0,Q=0,E=0,I=0,S=0; double rr[2]={},ii[2]={},dr[2]={},di[2]={};')
s=s.replace('J+=4*(qi*pr-qr*pi)/NX;', '''for(int k=0;k<2;k++){
     double C=cos(2*M_PI*k*x/25)/NX,D=-sin(2*M_PI*k*x/25)/NX;
     rr[k]+=qr*C-qi*D;ii[k]+=qr*D+qi*C;dr[k]+=pr*C-pi*D;di[k]+=pr*D+pi*C;
    }
    J+=4*(qi*pr-qr*pi)/NX;''')
s=s.replace('%.13g\\n",t/stride*100,J,Q,S,E,I);','%.13g %.13g %.13g\\n",t/stride*100,J,Q,S,E,I,4*(ii[0]*dr[0]-rr[0]*di[0])/B,4*(ii[1]*dr[1]-rr[1]*di[1])*m/(B*m1));')
s=s.replace('mod==1?run<1,true>','mod==1?run<25,true>')
Path('multi.cpp').write_text(s)
x,y=np.unravel_index(np.arange(125),(25,5))
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
m1=np.sqrt(m*m+(2-2*np.cos(2*np.pi/25))/8)
u=np.exp(2j*np.pi*y/5);v=u*np.exp(2j*np.pi*x/25)
noise=.001*np.random.default_rng(1101).normal(size=(2,125))
assert len(set(zip((5*y)%25,(5*y+x)%25)))==125
for i,j in [(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]:
 f=(u+v)/np.sqrt(2) if i else v
 p=(i*u+j*v*m1/m)/np.sqrt(2) if i else j*v
 np.vstack([f.real,p.imag,noise]).tofile(f'{i}_{j}.bin')
print(m,m1,m/m1)
