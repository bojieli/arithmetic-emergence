import csv,numpy as np
data=list(csv.DictReader(open('grid.csv')))+list(csv.DictReader(open('C.csv')))
print('max error',max(abs(float(r['end'])) for r in data))
for code in ['700d100','525d180','475d260']:
 print(code,*[(r['w'],r['end']) for r in data if r['code']==code])
