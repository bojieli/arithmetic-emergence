from pathlib import Path
s=Path('stable.cpp').read_text()
s=s[:s.index(' auto drift=')]+''' auto drift=[&](double d){
  for(int i=1;i<n;i++)a[i].s+=d*a[i].p;
  for(int j=0;j<2;j++){
   double c=cos(2*W[j]*d),s=sin(2*W[j]*d);
   for(int i=1;i<n;i++){
    auto&u=a[i].q[j];
    double v=c*u.v-s*u.w,w=c*u.w+s*u.v;
    u.x+=(w-u.w)/(2*W[j]);u.y-=(v-u.v)/(2*W[j]);
    u.v=v;u.w=w;
   }
  }
 };
'''+s[s.index(' auto kick='):]
s=s.replace('z.U[j]*u.','(z.U[j]-W[j]*W[j])*u.').replace('rotate(d/2);','').replace('(m[j]*u.y+u.v)','((m[j]+W[j])*u.y+u.v)').replace('W[j]*v.x-v.w','2*W[j]*v.x-v.w')
Path('gyro.cpp').write_text(s)
Path('gyrojobs.py').write_text(Path('stable.py').read_text().replace('./stable','./gyro').replace("f's_","f'g_"))
