from score import *
for j in [1,0,2]:
 for q in 'lmp':
  try:
   v,r=measure('low',q,j)
   w,s=measure('high',q,j)
  except FileNotFoundError:continue
  print(j,q,'speed ratio rate ratio rate deviation from 4x ppm',w/v,s/r,s-4*r)
