from pathlib import Path
s=Path('base.cpp').read_text()
s=s.replace(' auto read=',Path('flow.inc').read_text()+' auto read=')
s=s.replace('double center=L/2+M/Q;', 'double center=L/2+xpos/dt;').replace('<<dt*M/Q<<" "<<(imax','<<xpos<<" "<<(imax')
s=s.replace('  cout<<endl;', '  cout<<" "<<dt*M/Q<<" "<<abs(v)/abs(R[imax])<<" "<<check<<" "<<vmin<<" "<<vmax<<" "<<qmin<<endl;')
s=s.replace('  for(int w=lo+range;w<=hi-range;w++)for(int j=0;', '  auto audit=advance(n,gn);\n  for(int w=lo+range;w<=hi-range;w++)for(int j=0;')
s=s.replace('  for(int w=lo+range;w<=hi-range;w++)for(int i=0;', '  audit();\n  for(int w=lo+range;w<=hi-range;w++)for(int i=0;')
Path('wave.cpp').write_text(s)
