from pathlib import Path
s=Path('parent.cpp').read_text().replace('bool nl,int time','bool nl,int time,double h').replace('q[0]=p[0]=amp;', 'q[3]=p[3]=amp*(1-h);q[4]=p[4]=amp*h;')
s=s[:s.index('  for(int d:')]+'''  for(int d:{24,48})for(double amp:{.03,-.03,.1})for(double h:{0.,.05,.25,.5})run(tag,d,amp,true,time,h);
 }
}
'''
Path('model.cpp').write_text(s)
