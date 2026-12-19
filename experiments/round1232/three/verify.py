from core import *
def read(n):return list(csv.DictReader(open(n+'.csv')))
def compare(a,b,keys):return max(abs(float(i[k])-float(j[k])) for i,j in zip(a,b,strict=True) for k in keys)
E=read('energy')
print('energy grid',compare(E[:54],E[54:],['relative','ratio','ordinary','central','total']))
print('launch',max(abs(float(row['ratio'])-float(row['launch'])) for row in E if row['t']=='0' and row['r']=='1'))
s=read('scores')
print('max steps',max(float(r['maxstep']) for r in s),'min',min(float(r['minstep']) for r in s),'min amp',min(float(r['amp']) for r in s))
T=read('taper');k=['light','heavy','gap']
print('taper grid',compare(T[:12],T[12:],k),'effect',compare(T[12:],s[:12],k))
print('widths',[widths(m,0) for m in masses])
print('post peaks',[(r['a'],r['W'],r['r'],max(abs(float(r[x])) for x in k)) for r in s if r['start']=='200'])
