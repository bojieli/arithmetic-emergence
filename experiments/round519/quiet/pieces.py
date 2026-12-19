from predict import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
orig=subprocess.check_output
def override(args,**kw):
 args[0]='./pieces'
 return orig([*args,mode],**kw)
subprocess.check_output=override
execsrc=Path('predict.py').read_text().split('def tests')[0].split('def run(arg):')[-1]
exec('def search(arg):'+execsrc.replace("f'p_","f'piece{mode}_"))
def jobs():
 for w in [.394591845,.407]:
    for S,D,v,L in [(300,120,.02,1090),(450,120,.02,1390),(620,240,.012,1000),(700,100,.016,1040)]:
        T=2*S+D+120
        yield (w,1,.05,L,S,v,D,[0],'new'+str(S),T,0)
for mode in ['1','2']:
 with ThreadPoolExecutor(8) as p:list(p.map(search,jobs()))
