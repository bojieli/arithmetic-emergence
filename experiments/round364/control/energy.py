from pathlib import Path
s=Path('kernel.cpp').read_text()
a=s.index(' double minus=')
b=s.index(' }}',a)
s=s[:a]+''' double lo=C(r.w-s.w,t,h),hi=C(r.w+s.w,t,h);
 total+=c*((.5+U/4)*lo+(.5-U/4)*hi);
 stat+=c*(lo+hi);
 sum+=c*(lo-hi)/(2*r.w*s.w);
''' +s[b:]
Path('energy.cpp').write_text(s)
