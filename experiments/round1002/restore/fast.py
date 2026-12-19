from pathlib import Path
s=Path('../../round984/stretch/wave.cpp').read_text()
s=s.replace('if(t+r<=0)return;', 'if(t+r<=0)return;')
s=s[:s.index('    double x=0,y=0,z=0;')]+s[s.index('}\nint main'):]
s=s.replace('graph(v,s);','').replace('Y.step(v,n);','')
s=s.replace('x*(2+x);v[i]=(1+x)*Y.f[i];','x*(2+x);')
s=s.replace('v[o]+=.5*z.f[i]*b*b;','').replace('v[o]+=z.f[i]*b*z.b[o];','').replace('v[i]=.5*Y.f[i]*m[i]+x*s[i];','')
Path('delayed.cpp').write_text(s)
