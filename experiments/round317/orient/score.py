from predict import *
def rows(file):return [list(map(float,s.split())) for s in open(file)]
def sensitivity(cal,z):
 # Exact worst case for independent absolute speed errors ±z. All measured speeds are positive.
 def span(v):
  def shift(sign):
   return extract([[a+sign*(1 if n else -1)*z,b-sign*(1 if n else -1)*z]for n,(a,b) in enumerate(v)])
  return max(abs(shift(1)-extract(v)),abs(shift(-1)-extract(v)))
 return [abs(2*sigma(d)-1)*span(cal['axis'])+abs(2-2*sigma(d))*span(cal['face']) for d,a,b in dirs]
for tag in ['base','axis','mixed','sixth']:
 cal=json.load(open(tag+'.json'))
 hi=rows(tag+'.txt');lo=rows(tag+'-low.txt')
 assert len(hi)==len(lo)==10
 print(tag,'minimum denominator',min(r[-2]for r in hi),'positive count',sum(r[-1]for r in hi))
 print('speed noise',sensitivity(cal,1e-6))
 for a,b in zip(hi,lo):
  if a[1]!=128:continue
  ratio=complex(*a[2:4]);ideal=complex(*cal['pred'][int(a[0])][1:3])
  assert abs(ratio-ideal)<.002
  print(int(a[0]),abs(ratio-ideal),abs(ratio-complex(*b[2:4])))
 if tag in ('mixed','sixth'):
  for a,b in zip(rows('center-'+tag+'.txt'),rows('curl-'+tag+'.txt')):
   if a[1]==128:
    print('center',int(a[0]),a[3],b[3],a[3]/b[3])
    assert b[3]<1e-7 and b[2]<.002 and (a[3]<.001 or b[3]<a[3]/100)
