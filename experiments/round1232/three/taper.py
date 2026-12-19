from core import *
rows=[]
for n in [80,96]:
 for a,W in cases():
  if not a:continue
  s,l=timing(a,W,n,True)
  rows.extend(s)
save('taper',rows)
