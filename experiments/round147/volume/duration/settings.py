from radial import *
from design import sequence as base
def jobs(j):
    return {f'r{j}g{round(g*1000)}':dict(config(2,90,0.,g,18,45,True,.1),matched=bool(j)) for g in (0.,.032)}
def sequence(c):
    return base(c)+[int(c['matched']),mass]+[t for v in lattice(c['period'])for t in (v.real,v.imag)]
