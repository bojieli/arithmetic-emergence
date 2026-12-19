import glob,math
for f in sorted(glob.glob('refine*.txt')+glob.glob('*long*.txt')+glob.glob('positive*.txt')):
 d=[list(map(float,l.split())) for l in open(f).readlines()[1:]]
 if not d:continue
 def slope(a,b):
  pts=[(r[0]-(a+b)/2,math.log(r[1])) for r in d if a<=r[0]<=b]
  return sum(x*y for x,y in pts)/sum(x*x for x,y in pts)
 windows=[(60,140)] if 'positive' in f else [(3000,6000),(6000,9000),(3000,9000),(15000,22500),(22500,30000)]
 print(f,d[-1][0],round(max(r[1] for r in d)/d[0][1],4),*[round(slope(a,b),9) for a,b in windows if b<=d[-1][0]])
