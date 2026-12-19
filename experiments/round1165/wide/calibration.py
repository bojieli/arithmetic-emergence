import sys
sys.path.insert(0,'../../round1146/common')
import common,verify
import numpy as np
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def data(tag):
 q=np.load('compact/'+tag+'-modes.npz')['nominal']
 p=common.phase(q[:,5]+1j*q[:,6])
 v=np.load('compact/'+tag+'.npz')['params'][3]
 return p,np.arange(len(p))*np.sqrt(1-v*v)
common.raw=verify.raw=data
Path('tables').mkdir(exist_ok=True)
common.search('pair',['rest','wide'])
low,high=map(int,Path('tables/pair-f.bracket').read_text().split())
lb=verify.cycle(Path(f'tables/pair-f{low}.cycle'),False)
d=np.load(f'tables/pair-f{high}.npz')
print('pair lower,upper',lb,high)
for tag in ['rest','wide']:
 p,t=common.get(tag)
 print(tag,verify.table_score(np.interp(p,d['x'],d['y']),t))
