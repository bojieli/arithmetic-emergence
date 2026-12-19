import csv
rows=list(csv.DictReader(open('validation.csv')))
for key in ['e150','e100','track']:
 group=[r for r in rows if r['style']=='quad' and r['key']==key]
 print('S525 D180',key,'largest errors')
 for metric in ['endpoint','average','maxerr','rms','returnErr','speed','relative']:
    print(metric,max(abs(float(r[metric])) for r in group))
 print('vpeak',min(float(r['peak']) for r in group),max(float(r['peak']) for r in group))
