from statistics import median
from math import isfinite
def read(path):
 return [[v if i==6 else float(v)for i,v in enumerate(row.split())]for row in open(path)]
if __name__=='__main__':
 r=read('result.txt')
 assert len(r)==1200 and all(all(i==6 or isfinite(v)for i,v in enumerate(t))for t in r)
 assert len(set((t[0],t[5],t[6])for t in r))==1200
 print('max balance, min gap, max ref divergence, min ref norm',max(t[7]for t in r),min(t[8]for t in r),max(t[14]for t in r),min(t[15]for t in r))
 for mode in ('project','filtered','unfiltered','omit','bare'):
  for n in (4,8,16,32):
   a=[t for t in r if t[6]==mode and t[5]==n]
   assert len(a)==60
   z=[median(t[k]for t in a) for k in [9,10,11,12,13]]
   print(mode,n,*['%.6g'%v for v in z],max(t[10]for t in a),max(t[13]for t in a))
   if n==32:print('rates',prev[1]/z[1],prev[4]/z[4])
   prev=z
