import csv,collections
data=list(csv.DictReader(open('outcomes.csv')))
names=['native_only','alternative_unique','alternative_multiple','ambiguous','abstain']
def sums(vals):
 return [sum(int(v[k]) for v in vals) for k in names]
print('total',len(data)*200)
for n in ['125','625']:
 for tr in ['native','alt','unseen','rotated']:
  a=[d for d in data if d['N']==n and (d['truth']==tr or tr=='alt' and d['truth'] not in ['native','rotated','unseen'])]
  print(n,tr,sums(a))
  if tr in ['unseen','rotated']:
   print('max native only',max((int(d['native_only']),d['e'],d['retained']) for d in a))
   print('max alt',max((int(d['alternative_unique'])+int(d['alternative_multiple']),d['e'],d['retained']) for d in a))
for n in ['125','625']:
 print('adversarial retained threshold for guaranteed native')
 for e in ['0.00025','0.001','0.005','0.015','0.03','0.06']:
  a=[r for r in csv.DictReader(open('adversary.csv')) if r['N']==n and r['e']==e and r['rival'] not in ['rotated','unseen']]
  print(n,e,1+int(n)-min(int(r['min_erasures_per_band']) for r in a))
