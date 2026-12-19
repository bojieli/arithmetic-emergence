from pathlib import Path
s=Path('source.cpp').read_text()
assert s.count('u[a0]=a*cc[j];p[a0]=m*a*ss[j];')==1
s=s.replace('u[a0]=a*cc[j];p[a0]=m*a*ss[j];','''double F=a*atof(argv[9]),sign=atof(argv[10]);
   u[a0]=F*(cos(2*M_PI*j/5)+sign*cos(4*M_PI*j/5));
   p[a0]=F*(sqrt((1-cos(2*M_PI/5))/4)*sin(2*M_PI*j/5)+sign*sqrt((1-cos(4*M_PI/5))/4)*sin(4*M_PI*j/5));''')
s=s.replace('for(double pos:{xe,xq}){','for(int mode:{1,2}){double pos=xe;')
s=s.replace('qr+=v*cc[j];qi-=v*ss[j];','qr+=v*cos(2*M_PI*mode*j/5);qi-=v*sin(2*M_PI*mode*j/5);')
assert 'mode*j' in s and 'double pos=xe' in s
Path('together.cpp').write_text(s)
