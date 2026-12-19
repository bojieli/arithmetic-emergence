from choose import *
s=json.loads(Path('solutions.json').read_text())
raw=json.loads(Path('held.json').read_text())
w={tag:row['w'] for tag,row in s['rows'].items()}
def lower(weight,row,sgn,skew):
 return sum(min(sgn*v*y for y in (row[str(t)] if skew else [row[str(t)][2]])) for v,t in zip(weight,times))
out={}
for d in [1,2,4,16,64]:
 for skew in (False,True):
  pos=[];neg=[];orientation=[]
  for R in [37,43,53,67,79]:
   f=raw[f'{R}/{d}']
   orientation.extend((-max(q['4'] if skew else q['4'][2:3]),tag,R) for tag,q in f.items())
   for tag,z in w.items():
    pos.append((lower(z,f[r['ref']],1,skew),tag,R))
    neg.append((lower(z,f[tag],-1,skew),tag,R))
  print(d,skew,*[min(v) for v in (pos,neg,orientation)])
  out[f'{d}/{skew}']=dict(pos=min(pos),neg=min(neg),sign=min(orientation))
print('gap',min(q['gap'] for q in s['rows'].values())-s['E']-1.e-7)
for label,y in s['ranks'].items():
 m=y['equal'] or y['witness'];print(label,y['tag'],'gain',m['gain'])
 for side in ('positive','negative'):
  print(side,[(round((1/80**2+int(i)/1024*(1/36**2-1/80**2))**-.5,6),round(x,8)) for i,x in m[side].items()])
Path('scores.json').write_text(json.dumps(out,indent=1))
