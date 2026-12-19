import tempfile,json,subprocess as sp
from pathlib import Path
cases={}
for d in [4,6,8]:
 for a in ([0,.55,.90,1.25]if d==4 else[0,.90]):
    cases['d%d-a%d'%(d,round(100*a))]=(d,a,4,.6,160,0,.8,10,20,22,1)
cases.update(free=(4,.90,0,.6,160,0,.8,10,20,22,1),broad=(4,0,4,.6,160,0,.8,10,20,22,1.1),
    box=(4,.9,4,.6,160,24,.8,10,20,22,1),boxrest=(4,0.,4,.6,160,24,.8,10,20,22,1))
def execute(cases,file='evolve.cpp',prefix='shape'):
 with tempfile.TemporaryDirectory()as tmp:
    exe=Path(tmp)/'wave'
    sp.run(['c++','-std=c++17','-O3',file,'-o',exe],check=True)
    for name,k in cases.items():
        with open(f'{prefix}{round(100*k[3])}.dat')as field,open(name+'.tsv','w')as out:
            sp.run([exe,*map(str,k)],stdin=field,stdout=out,check=True)
        print(name,flush=True)
if __name__=='__main__':execute(cases)
