from grid import *
from concurrent.futures import ThreadPoolExecutor
jobs=[(w,h,dt,905,525,.016,180,[0],'525d180',1350,0) for w in [.394591845,.407,.38798,.3894] for h,dt in [(1,.05),(.5,.025)]]
with ThreadPoolExecutor(8) as p:list(p.map(search,jobs))
