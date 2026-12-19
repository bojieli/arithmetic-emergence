from pathlib import Path
s=Path('parent.cpp').read_text()
s=s[:s.index(' vector<Wave> y')]+''' vector<Wave> table(R+2);
 for(int i=0;i<=R;i++)x[i][0]=Amp*env(i*dx,12.);
 int lo=int(floor((40/c-5)/dt))-2,hi=int(ceil((40/c+5)/dt))+2;
 auto nodes=gauss(atoi(argv[2]));
 vector<array<double,2*nk>>responses(hi+1);
 vector<double>ray(hi+1);
''' +s[s.index(' for(int tick=0;'):s.index('  double t=(tick-start)')] + Path('sum.inc').read_text()
s=s.replace('int main(',Path('integral.inc').read_text()+'\nint main(')
Path('sum.cpp').write_text(s)
