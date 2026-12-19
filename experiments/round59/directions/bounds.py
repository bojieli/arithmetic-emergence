from run import *
def upper(rows):
 # A best closed arc can start at its leftmost occupied phase.
 angles=sorted(x['phase_error']%math.pi for x in rows if x['magnitude']>1e-12)
 if not angles:return 0
 n=len(angles);angles+=[x+math.pi for x in angles]
 return max(sum(y-x<=math.pi/5+1e-10 for y in angles[i:i+n]) for i,x in enumerate(angles[:n]))
def check_frame(m):
 # x, y, q enter the counter correction only through their residues.
 # Include periodic seams and both short and long translations.
 checks=0
 for q in range(5):
  def F(x,y,z):return ((x-q)%m,y%150,(z-q*y)%5)
  def step(site,dx,dy):
   x,y,z=site
   return ((x+dx)%m,(y+dy)%150,(z+dy*x)%5)
  for x in list(range(5))+list(range(m-5,m)):
   for y in list(range(5))+list(range(145,150)):
    for z in range(5):
     for k in (1,-1,5,-5):
      for dx,dy in ((k,0),(0,k)):
       site=x,y,z
       assert F(*step(site,dx,dy))==step(F(*site),dx,dy)
       checks+=1
 return checks
if __name__=='__main__':
 out=dict(frames={m:check_frame(m) for m in (150,300)},bounds=[])
 for axis,m in [(0,150),(0,300),(1,300),(2,300)]:
  if not Path(f'{axis}-{m}.txt').exists():continue
  rows=load(axis,m)
  for t in ([i] for i in range(180,301,15)):
   group=[r for r in rows.values() if not r['blank'] and r['tick'] in t]
   record=dict(axis=axis,m=m,t=t,correct=sum(x['correct'] for x in group),n=len(group),upper=upper(group))
   assert record['upper']>=record['correct']
   out['bounds'].append(record)
  group=[r for r in rows.values() if not r['blank'] and r['tick'] in (180,240)]
  pooled=dict(axis=axis,m=m,t=[180,240],correct=sum(x['correct'] for x in group),n=len(group),upper=upper(group))
  assert pooled['upper']>=pooled['correct']
  out['bounds'].append(pooled)
  print(axis,m,[(r['correct'],r['upper']) for r in out['bounds'][-10:]])
 if len(out['bounds'])==40:
  Path('bounds.json').write_text(json.dumps(out,indent=1)+'\n')
