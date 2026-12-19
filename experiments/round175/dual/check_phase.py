from score import *
from phase import J
for name,s,j,t in J:
 j0,s0,r=data(name)
 assert j0==j and list(s)==s0
 def labels(t):return ''.join(str(read(r[t],int(t>300),c)[0])for c in (0,1))
 print(name,*(labels(t)for t in (294,374,384,385,386)),*[round(.5-abs(z-round(z)),5)for z in [read(r[384],1,c)[4]for c in [0,1]]],round(min(min(r[t][5:7])for t in range(294,396)),6))
