import math,glob
for f in sorted(glob.glob('*3[37].txt')):
 rows=[list(map(float,l.split())) for l in open(f)]
 assert rows[-1][0]==150
 def slope(i,a,b):
  t=[(r[0]-(a+b)/2,math.log(r[i])) for r in rows if a<=r[0]<=b]
  return sum(x*y for x,y in t)/sum(x*x for x,y in t)
 print(f,'max y,w,odd,tot',*[round(max(r[i] for r in rows)/rows[0][i],5) for i in [1,2,3,4]])
 if '37' in f:
  for i in [1,2]:print('slope',i,*[round(slope(i,a,b),7) for a,b in [(60,100),(100,140),(60,140)]])
