import json,pathlib,csv
files=sorted(pathlib.Path('results').glob('*/*/*.out'))
assert len(files)==72
rows=[x for f in files for x in json.loads(f.read_text())]
with open('summary.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
for noise in [1e-6,1e-5]:
 for length in (32,120,1200):
  for width in [96,384,576]:
   for method in ('original','local'):
    for h,d in [(1,.125),(1,.0625),(.5,.0625)]:
     a=[r for r in rows if (r['noise'],r['length'],r['method'],r['width'],r['h'],r['dt'])==(noise,length,method,width,h,d) and r['seed']!=145 and r['valid']]
     def count(func):
      return sum(all(any(r['seed']==s and r['pulse']==p and func(r) for r in a) for p in [-.02,.02]) for s in range(146,153))
     print(noise,length,width,method,h,d,'read raw pass pair gap control',count(lambda r:True),count(lambda r:r['raw']<=500),count(lambda r:max(r['individual'],r['pair'])<=500),count(lambda r:r['pair']<=500),count(lambda r:r['gap']<=.05),sum(r['pulse']==0 and max(r['individual'],r['pair'])<=500 for r in a))
