import csv
r=list(csv.DictReader(open('summary.csv')))
for dt in ['0.025','0.0125']:
 for e in ['0','1']:
  for n in [11,15,19,25,31,41,51,101]:
   a={int(i['mode']):float(i['pmedian']) for i in r if i['n']==str(n) and i['t']=='100' and i['dt']==dt and i['energy']==e and i['exponent']=='6' and i['j']=='6'}
   if len(a)==12: print(dt,e,n,*(round(a[j],4) for j in (0,1,2,3,4,5,7,8,11)))
