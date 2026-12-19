import subprocess as p,tempfile
from pathlib import Path
cases={'base':(4,4,0,1),'medium':(6,4,0,1),'fine':(8,4,0,1),'half':(4,4,0,2),'box':(4,4,24,1),'free':(4,0,0,1)}
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'run'
    p.run(['c++','-O3','-std=c++17','reverse.cpp','-o',exe],check=True)
    for name,(d,g,extra,cad) in cases.items():
        with open('auditshape60.dat') as field,open(name+'.tsv','w')as out:
            p.run([exe,*map(str,[d,.9,g,.6,80,extra,.8,10,20,22,1,cad])],stdin=field,stdout=out,check=True)
        print(name,flush=True)
