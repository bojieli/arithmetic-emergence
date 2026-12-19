import json
from score import read
D=json.load(open('summary.json'))
assert len(D)==76,len(D)
for k,x in D.items():
 assert x['dM']<1e-8 and x['overlap']<1e-8 and x['dE']<2e-5
 rows=read(k)
 assert len(rows)==(2001 if k.startswith('long')else 1201)
 assert all(len(r)==20 and r[0]==j*20 for j,r in enumerate(rows))
def mean(k):return D[k]['late']['u50'][1]
def assess(grid,d,phase):
 a,b=grid+d+'p'+phase,grid+'-1p'+phase
 u,v=D[a],D[b]
 assert abs(u['E0']-v['E0'])<1e-12
 early=u['early']['a50'][0]>.15 and u['early']['b50'][2]<.01 and v['early']['a50'][2]<.05
 late=u['late']['a50'][0]>.10 and u['late']['b50'][0]>.03
 gain=mean(a)-mean(grid+d+'a')-mean(grid+'b')>.03
 vs=mean(a)-mean(b)>.03
 print(a,'early, late tags, gain, vs dispersed',early,late,gain,vs)
 return early,late,gain,vs
for pr,tag,expected in [('', '1',(True,False,True,True)),('', '2',(False,False,True,True)),('heavy','1',(True,True,False,True))]:
 for grid in ['std','refined','larger']:
  for p in (['0','.5','1','1.5']if grid=='std'else['0']):
   assert assess(pr+grid,tag,p)==expected
print('record count, diagnostics and phase-specific claim checks passed')
