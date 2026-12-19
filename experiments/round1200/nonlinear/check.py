import numpy as np
for name,count in [('measured',36),('compact',40)]:
 t=np.loadtxt(name+'.log')
 assert len(t)==count and np.isfinite(t).all()
 rows={tuple(row[:4]):row[4:] for row in t}
 assert len(rows)==count
 if name=='measured':
  for N in [4096,8192]:
   for r,ray in [(.5,1.004628884258115),(.8,.8822557962586892)]:
    score=rows[N,1,r,.001]
    print(N,r,'velocity',score[0],'ray gap',score[0]-ray)
    assert abs(score[0]-ray)<.01
    assert score[0]>np.sqrt(.95) if r==.5 else score[0]<np.sqrt(.95)
 else:
  for r in [.5,.8]:
   for a in [0,.001,.02,.1]:
    score=rows[8192,8,r,a]
    print(r,a,'beyond',*score[4:],'last halving',score[4]-rows[8192,4,r,a][4])
    if a==.001:assert score[4]>.25 if r==.5 else score[4]<.05
