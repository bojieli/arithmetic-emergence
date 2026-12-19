from pathlib import Path
s=Path('base.cpp').read_text()
s=s.replace(' auto read=',Path('flow.inc').read_text()+' auto read=')
s=s.replace('double center=L/2+M/Q;', 'double center=L/2+xpos/dt;').replace('<<dt*M/Q<<" "<<(imax','<<xpos<<" "<<(imax')
s=s.replace('  cout<<endl;', '  cout<<" "<<dt*M/Q<<" "<<abs(v)/abs(R[imax])<<" "<<check<<" "<<vmin<<" "<<vmax<<" "<<qmin<<endl;')
s=s.replace('  for(int w=lo+range;w<=hi-range;w++)for(int j=0;', '  auto audit=advance(n,gn);\n  for(int w=lo+range;w<=hi-range;w++)for(int j=0;')
s=s.replace('  for(int w=lo+range;w<=hi-range;w++)for(int i=0;', '  audit();\n  for(int w=lo+range;w<=hi-range;w++)for(int i=0;')
Path('wave.cpp').write_text(s)
s=s.replace('double A=.25*','double A=1.5*').replace(',D=.25*',',D=1.5*')
t=Path('smooth.txt').read_text()
insert=t[t.index("''' if(d!=8")+3:t.index(" links;''')")]+ ' links;'
s=s.replace(' array<array<int,4>,125> links;',insert)
s=s.replace('Z A{},B1{},V{};', 'Z A{},B1{},V{},I{};double total=0;').replace('V+=hk*U[i];','V+=hk*U[i];I+=hk*norm(R[i]);total+=h*norm(R[i]);')
s=s.replace('return min(abs(A)', '''Z r=I*A*conj(B1);
   cout<<" "<<abs(I)/total<<" "<<arg(r*r)<<" "<<total*dt<<" "<<min(abs(A),abs(B1))*.005/d;
   return min(abs(A)''')
s=s.replace('for(int i:{loc,imax,L/2})for(int r:{1,2,4})cout<<" "<<obs(i,r);','for(int r:{1,2,4}){int k=obs(loc,r);cout<<" "<<k;}')
assert 'pass<24' in s and '1.5*(y==b)' in s
Path('wave.cpp').write_text(s)
