from csv import DictReader
from collections import Counter
with open('check.csv') as f: rows=list(DictReader(f))
assert len(rows)==234
print('cases',len(rows))
assert len(set((x['N'],x['k'],x['spectrum']) for x in rows))==234
for x in rows:
 assert x['predicted_degree']==x['first_degree']
 assert x['predicted_time']==x['time']
 assert int(x['derivative'])<0
print('degree, time, sign checked')
print('d minus time',Counter(int(x['first_degree'])-int(x['time']) for x in rows))
