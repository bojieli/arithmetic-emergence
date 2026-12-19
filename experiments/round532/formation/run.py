import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path('../../round525/clock')
src=(root/'disorder.py').read_text().split("if __name__")[0]
src=src.replace("Path('clock.cpp').read_text()",'''(root/'clock.cpp').read_text().replace('#include<bits/stdc++.h>', '#include <cmath>\\n#include <fstream>\\n#include <iostream>\\n#include <iomanip>\\n#include <cassert>').replace('#include "modes.h"','')''')
src=src.replace("'g++','-march=native'","'clang++','-std=c++17','-mcpu=native'").replace("'50000'","'18000'").replace('w=100.;','w=80. if seed in [205,206] else 120. if seed in [207,208] else 100.;')
exec(src)
Path('data').mkdir(exist_ok=True)
def task(seed):
    job=('random' if seed<=208 else 'mix',seed)
    path,p,out=launch(job)
    assert p.wait()==0
    out.close()
    y=np.loadtxt(path+'.txt',skiprows=1)
    assert y.shape==(9001,10) and np.isfinite(y).all()
    np.savez_compressed(path,y=y)
    for suffix in ['.bin','.txt']:Path(path+suffix).unlink()
    print(seed,flush=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(task,range(201,213)))
