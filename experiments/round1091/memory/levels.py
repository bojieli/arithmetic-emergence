import csv
for src in ['','extra/','final/','fine/','sweep/']:
 a=list(csv.DictReader(open(src+'scores.csv')))
 print(src or 'primary')
 for mode in sorted(set(z['mode'] for z in a)):
  res=[]
  for floor in ['fixed','low','high','sign','relative']:
   C={d:sum(r['floor']==floor and r['window']=='30000' and r['mode']==mode and int(r['d'])==d and int(r['correct'])>=96 and not int(r['opposite']) for r in a) for d in range(1,6)}
   res.append(''.join(str(d) for d in C if C[d]==2) or '-')
  print(mode,*res)
