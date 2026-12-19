from pathlib import Path
s=Path('weak.cpp').read_text()
s=s.replace('vector<Sum> totals(Y);','vector<Sum> totals(Y*n);')
a=s.index('    if(z==detector&&tick>start)');b=s.index('    p[i]=next;',a)
s=s[:a]+Path('moment.cpp').read_text()+s[b:]
s=s.replace('if(z==detector)totals[y]=sums;','totals[z*Y+y]=sums;').replace('if(abs(t-40/c)<=10.1)','if(t>0&&t-40/c<=10.1)')
s=s.replace('κ','kappa')
a=s.index('      if(W==L||W==detector)sums[j+9]');b=s.index('     }\n    }',a)
s=s[:a]+Path('links.cpp').read_text()+s[b:]
Path('solver.cpp').write_text(s)
