from grid import *
from concurrent.futures import ThreadPoolExecutor
jobs=[(.38798,h,dt,1040,700,.016,100,[0],'700d100',1620,0) for h,dt in [(1,.05),(1,.025),(.5,.025)]]
with ThreadPoolExecutor(3) as p:list(p.map(search,jobs))
