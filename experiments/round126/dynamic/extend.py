from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
src=Path('evolve.cpp').read_text().split(' while(p.read(f))')[0].replace('160:960','160:3840')
src+='''
 while(p.read(f)){
  for(int m:{0,1})run(p,1,320,.2,.8,m,0);
  if(p.N==1){for(int R:{320,1280})run(p,1,R,.2,.8,3,0);}
 }
 assert(id==6);
}
'''
with TemporaryDirectory() as d:
 f=Path(d)/'test.cpp';f.write_text(src)
 sp.run(['c++','-std=c++17','-O3',f,'-o',f.with_suffix('')],check=True)
 with open('long_traces.txt','w') as out:sp.run([f.with_suffix('')],stdout=out,check=True)
sp.run(['python3','summarize.py','long_'],check=True)
