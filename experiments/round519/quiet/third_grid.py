from grid import *
jobs=[(.38798,)+j[1:] for j in tests() if j[0]<.4]
with ThreadPoolExecutor(12) as p:list(p.map(search,jobs))
