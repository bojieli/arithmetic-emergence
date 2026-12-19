from score import *
base=[(j,r)for j,r in json.load(open('primary.json')) if j[-1]==19.5]
rest=base[0]
assert rest[0][4]==0
hold=json.load(open('holdout.json'))
ordinary=base+[(j,r)for j,r in hold if j[4]==j[1]==1 and j[7]==120]
assert len(ordinary)==62 and len({tuple(j)for j,r in ordinary})==62
groups={'ordinary':ordinary,'motion':[rest]+[(j,r)for j,r in hold if j[4]==-1],'twist':[rest]+[(j,r)for j,r in hold if j[1]==-1],'larger':[rest]+[(j,r)for j,r in hold if j[7]==180],'phase':[rest]+json.load(open('phases.json'))}
out={}
for group,rows in groups.items():
 print(group)
 out[group]=study(rows)
 if group=='larger':
  print('larger labels vs reference')
  for x in out[group][1:]:
   y=next(z for z in out['ordinary'] if z['job'][2:4]==x['job'][2:4] and z['job'][6])
   print(x['job'][3],x['normal'][0]['report']['time']-y['normal'][0]['report']['time'],abs(x['normal'][0]['report']['intensity']-y['normal'][0]['report']['intensity']))
Path('groups.json').write_text(json.dumps(out))
