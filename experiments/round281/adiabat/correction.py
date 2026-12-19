from score import *
C=load('finite.txt',5)
rows=data()
result=[]
for kind in [0,2]:
 for b in sorted({s['B']for s in rows}):
  z=[s for s in rows if s['B']==b and s['kind']==kind]
  if not z:continue
  def err(s):return wrap(s['actual']-s['pred']-C[8192,kind,s['r'],s['n'],s['j']][0]/s['M'])
  d=dict(kind=kind,B=b,ncase=len(z),before=max(s['phase']for s in z),after=max(abs(err(s))for s in z),pair=max(s['ratio']for s in z),improve=sum(abs(err(s))<s['phase']for s in z))
  print(d);result.append(d)
print('max C quadrature discrepancy',max(abs(v[0]-C[2048,*i[1:]][0])for i,v in C.items()))
Path('correction.json').write_text(json.dumps(result,indent=1)+'\n')
