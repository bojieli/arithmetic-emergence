from pathlib import Path
s=Path('field.cpp').read_text().split('#include <random>')[0];p=Path('early.inc').read_text()
for kind,t in [('ld','long double'),('dd','D')]:
 a=s[:s.index('using Field')];b=s[len(a):].replace("D{}","der{}").replace("D[","der[")
 b=b.replace('array<double,S>','array<'+t+',S>').replace('double lap',t+' lap').replace('double a=0;',t+' a=0;').replace('double u=0;',t+' u=0;').replace('double diff=',t+' diff=').replace('double t=0;',t+' t=0;').replace('double den=',t+' den=').replace('double w=k',t+' w=k').replace('double b=gn',t+' b=gn').replace('double avg=',t+' avg=').replace('double f=src',t+' f=src')
 Path(kind+'.cpp').write_text(a+('#include "dd.inc"\n'if kind=='dd'else '')+b+p.replace('VALUE','d.h'if kind=='dd'else 'd'))
