"""R304 cases incl both TT and pair sources, all signs. Time-centering '2'."""
import stencil
from experiment import *
from statistics import median
print('n type count min_abs_den max_recoil_only median_div max_div')
for n in (8,32,128):
 for name,pols in [('tt',(0,1)),('pair',(-1,))]:
  G=[];D=[];R=[]
  for geometry in geometries:
   for r in (0,1,2):
    for pol in pols:
     for signs in product((1,-1),repeat=4 if pol<0 else 3):
      g,_,rows=run(n,r,geometry,signs,pol)
      G.append(g);R.append(rows[-1][1]);D.append(rows[-1][4])
  print(n,name,len(G),*['%.9g'%x for x in [min(G),max(R),median(D),max(D)]])
  assert min(G)>1e-8 and len(G)==96
