from run import *
src=(hist/'score.py').read_text().split('for h,L,start in')[0]
src=src.replace('[360,266,510,4]','[4]').replace('for u in [.8,1,1.2]',"for u in [.8,1,1.2,'21','12']").replace('locate(u,h,L,b)','get(u,h,b)').replace('locate(u,h,0,0)','get(u,h,0)')
exec(src)
assert len(rows)==440
def key(r):return tuple(str(r[k]) for k in ['h','b','start','x','y'])
old={key(r):r for r in csv.DictReader(open(hist/'scores.csv')) if r['L']=='4'}
orig=[r for r in rows if key(r) in old]
assert len(orig)==len(old)==168
print('archive max diff',max(abs(r[k]-float(old[key(r)][k])) for r in orig for k in ['peak','age','final','rms']))
def new(x):return x[:2] in ('21','12')
def category(r):
 if r['x']=='ideal':return 'single' if new(r['y']) else 'archive'
 if new(r['x']):return 'newpair'
 return 'cross' if new(r['y']) else 'archive'
for h,start in itertools.product([1,.5],[0,1300]):
 for group in ['single','newpair','cross','archive']:
    a=[r for r in rows if (r['h'],r['start'])==(h,start) and category(r)==group]
    z=max(a,key=lambda x:abs(x['peak']));age=max(a,key=lambda r:r['age'])
    print(h,start,group,len(a),z['x'],z['y'],z['b'],round(z['peak'],3),z['l'],z['r'],age['x'],age['y'],age['b'],round(age['age'],6),'failed',sum(abs(r['peak'])>500 or r['age']>.05 for r in a))
print('min',min(r['ret'] for r in rows),min(r['amp'] for r in rows))
for r in rows:
 if not r['start'] and (abs(r['peak'])>500 or r['age']>.05):print('fail',r['h'],r['b'],r['x'],r['y'],r['peak'],r['age'],r['first'])
