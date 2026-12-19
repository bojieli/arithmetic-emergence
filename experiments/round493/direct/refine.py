from ax import *
from pathlib import Path
def refine():
 for h in [1,.75,.5]:
    for dt in [.1,.05,.025]+([.0125] if h==.5 else []):
        for w in (.394591845,.407):
            for v in [0,.04]+([.08] if dt>=.025 else []):
                yield (w,v,h,dt,'kick' if v else 'boost')
def missing():
 return [j for j in refine() if not Path('axis_'+'_'.join(map(str,j))+'.npz').exists()]
if __name__=='__main__':
 with ThreadPoolExecutor(2) as pool:list(pool.map(run,missing()))
