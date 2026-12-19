from pathlib import Path
s=Path('modes.cpp').read_text()
s=s.replace('   R neutral(V)', '''   if(n==170*d)for(auto p:{&u,&past})for(auto &w:*p){
    w.f=0;
    w.m=0;
   }
   R neutral(V)''')
assert s!=Path('modes.cpp').read_text()
Path('isolate.cpp').write_text(s)
exec(Path('run.py').read_text().replace('modes.cpp','isolate.cpp').replace('pool.map(job,jobs)','pool.map(job,jobs[:13])').replace('data{k:02d}', 'iso{k:02d}'))
