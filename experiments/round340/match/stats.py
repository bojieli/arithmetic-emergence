from statistics import median
import sys
r=[list(map(float,x.split()))for x in open(sys.argv[1])]
assert len(r)==1360
for o,j in [(4,0),(4,1),(4,2),(4,3),(6,0)]:
 for kind in range(3):
  a=[[x for x in r if x[:3]==[o,n,kind]and x[4]==j]for n in (4,8,16,32)]
  def m(i):return [median(t[i]for t in b)for b in a]
  print(o,j,kind,*['%.3g'%z for z in m(8)],'rates',*[round(m(i)[-2]/m(i)[-1],2)for i in (7,8,9,12)])
