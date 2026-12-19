import csv
def read(name):
 with open(name+'.csv') as f:return list(csv.DictReader(f))
fits=read('fits')
actual=read('actual')
d=[]
for r in read('../blind/results'):
 z,=[x for x in fits if x['case']==r['k'] and x['h']==r['h'] and x['target']==r['m'] and x['pred']==r['model'].replace('linear','tangent')]
 d.extend(abs(float(z[j])-float(r[k])) for j,k in zip(['L','a','b','zeroRMS','rms'],['relative','ordinary','central','zero','error']))
print('max fit difference',max(d));assert len(d)==90 and max(d)<1e-8
peak=[];age=[]
tests=read('../blind/tests')
for z in actual:
 rs=[r for r in tests if r['k']==z['case'] and r['h']==z['h'] and r['b']==z['sign'] and r['m']==z['model']]
 peak.extend(abs(float(z[r['label']])-abs(float(r['peak']))) for r in rs)
 age.append(abs(float(z['age'])-max(float(r['age']) for r in rs)))
print('max ppm, age differences',max(peak),max(age));assert len(peak)==72 and max(peak)<1e-5 and max(age)<1e-8
for r in actual:
 if r['h']=='1':print(r['case'],r['model'],r['sign'],r['ok'])
