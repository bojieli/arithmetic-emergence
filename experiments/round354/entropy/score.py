from statistics import mean
print('L filtered g mean_dx mean_dmode mean_peak0 mean_peak160 joint_pass max_drift max_reverse_error')
for n in [10,20]:
 rows=[list(map(float,l.split())) for l in open('data%d.txt'%n)]
 assert len(rows)==48
 for filt in (0,1):
  for g in (0,.5,-.5):
   a=[r for r in rows if r[2]==filt and r[3]==g]
   assert len(a)==8
   x=[r[8]-r[4] for r in a];y=[r[11]-r[7] for r in a]
   if not g:assert max(map(abs,y))<1e-9
   print(n,filt,g,*[round(t,5)for t in (mean(x),mean(y),mean(r[5]for r in a),mean(r[9]for r in a))],sum(i<-.05 and j>.05 for i,j in zip(x,y)),max(abs(r[10]-1) for r in a),max(r[12]for r in a))
