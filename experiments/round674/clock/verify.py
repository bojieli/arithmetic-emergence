import numpy as np,csv
def read(file,tag,val):
 return [r for r in csv.DictReader(open(file+'.csv')) if r[tag]==val]
def worst(rows,key):return max(abs(float(r[key])) for r in rows)
x=read('single','mode','full')
assert len(x)==5 and worst(x,'error_ppm')<100
for s in (.03,.15,.4):
 q=read('pair','method','common'+str(s))
 assert len(q)==14 and worst(q,'ratio_error_ppm')<10
for p in ('False','True'):
 q=read('reference','prior',p)
 print(p,len(q),worst(q,'step_ppm'),worst(q,'center_omega_ppm'))
 assert len(q)==5 and worst(q,'step_ppm')<100
r=read('retest','tag','joint')
assert len(r)==10
print('joint',worst(r,'interval_ppm'),worst(r,'timing'),worst(r,'correction'))
for d in (220,260):
    q=np.loadtxt(f'triples{d}.csv',delimiter=',')
    from radar import obs
    a=obs(q)
    print('radar',d,a)
    assert abs(a[0]-float(read('radar','D',str(d))[0]['ratio']))<1e-10
