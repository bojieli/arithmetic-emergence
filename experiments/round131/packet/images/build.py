from pathlib import Path
p=Path('../packet.cu').read_text()
p=p.replace('constexpr int F=22;','constexpr int F=30;')
p=p.replace('  row.y[20]=fabs(q[i])+sqrt(z);row.y[21]=fabs(q[i]);','''  row.y[28]=fabs(q[i])+sqrt(z);row.y[29]=fabs(q[i]);
  double cx=cos((2*pi/r.m)*l.b),y=cos((2*pi/r.m)*l.c);
  row.y[20]=z*cx;row.y[21]=z*y;row.y[22]=z*(2*cx*cx-1);row.y[23]=z*(2*y*y-1);
  int dx=min(l.b,r.m-l.b),dy=min(l.c,r.m-l.c);
  double u0=dx*4==r.m?.5:dx*4<r.m?1.:0.,v0=dy*4==r.m?.5:dy*4<r.m?1.:0.;
  row.y[24]=z*u0*v0;row.y[25]=z*(1-u0)*v0;row.y[26]=z*u0*(1-v0);row.y[27]=z*(1-u0)*(1-v0);
''').replace('k>=20','k>=28')
Path('packet.cu').write_text(p)
