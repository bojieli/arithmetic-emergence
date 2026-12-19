import csv,sys
key=sys.argv[1];names=sys.argv[2].split(',');cols=sys.argv[3:]
print(*cols)
for r in csv.DictReader(open('metrics.csv')):
 if (r['name'] in names or names==['all']) and (r['window']==key or key=='allwindows'):
  print(r['name'],r['window'],*['%.8g'%float(r[k] or 'nan')for k in cols])
