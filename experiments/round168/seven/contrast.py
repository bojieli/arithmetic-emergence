from pathlib import Path
exec(Path('score.py').read_text().split('scores={}')[0])
for c in (0,1):
 for t in (262,277):
  for typ,idx,data,late in [('unique',4,'train2','second2'),('reuse',1,'reuse','reuseLate')]:
   def integral(k):
    x=R[k][t-182]
    return binval(x,idx,c)*(1. if c else x[6])
   e=integral('empty')
   direct=integral(late)-e
   old=integral('first2')-e
   cross=integral(data)-e-old-direct
   print('case',c,t,typ,'direct',abs(direct),'previous ratio',abs(old/direct),'mixed ratio',abs(cross/direct),'phase error change',math.remainder(phase(integral(data))-phase(integral(late)),7))
  for slot in [0,1]:
   points=[R['train'+str(k)][t-182]for k in range(7)]
   peak=[abs(binval(x,1 if slot==0 else 4,c))for x in points]
   print('peak ratios',slot,c,t,min(peak),max(peak))
