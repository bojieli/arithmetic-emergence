import sys
from collections import defaultdict
from statistics import mean
D=defaultdict(list)
with open('sample%s.txt'%sys.argv[2],'w')as f:
 for line in open(sys.argv[1]):
  x=list(map(float,line.split()))
  D[tuple(map(int,x[:3]))].append(x)
  if x[5] in (0,1,8,20,40,80,120,160):f.write(line)
ref={int(x[0]):(int(x[3]),x[5])for x in (list(map(float,l.split()))for l in open('../../round352/disorder/iso1.txt')) if x[1]==0}
held={int(x[2]):x for x in (list(map(float,l.split()))for l in open('../../round352/disorder/hold30_1.txt')) if x[3]==2 and x[4]==.5}
with open('summary%s.txt'%sys.argv[2],'w')as f:
 print('seed sub mode Q fixed_min best_min fixed_end best_end first_half_fixed first_half_best late_fixed late_bath late_interf late_total late_best late_best_distance late_totalbest_tag late_totalbest_total site_tag site_bath site_interf site_total late_dist_global late_dist_fixed err',file=f)
 for (seed,s,m),rows in D.items():
  q=rows[0][4]
  assert len(rows)==161
  if m!=4:
   assert ref[seed][0]==rows[0][3] and abs(q/ref[seed][1]-1)<1e-9
  if m==0 and s==1:
   assert abs(mean(x[23]*q for x in rows)-held[seed][11])<1e-7
  if m!=4:assert abs(rows[0][11]-1)<1e-10
  def low(j):return min(x[j]for x in rows)
  def half(j):return next((i for i,x in enumerate(rows)if x[j]<.5),161)
  def late(j):return mean(x[j]for x in rows[80:])
  vals=[q,low(8),low(12),rows[-1][8],rows[-1][12],half(8),half(12),*(late(j)for j in (8,9,10,11,12,6,16,19,20,21,22,23,25,26)),max(x[-1]for x in rows)]
  print(seed,s,m,*['%.9g'%v for v in vals],file=f)
