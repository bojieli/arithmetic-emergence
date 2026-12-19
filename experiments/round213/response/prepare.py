"""Generate observer records and maintain a separate key and numerical controls."""
from pathlib import Path
import random,json,sys
root=Path(sys.argv[1])
def modal(name):
 keep={}
 for line in (root/name).open():
  a,b,c,d,*u=line.split()
  keep[int(a),int(b),int(c),int(d)]=list(map(float,u))
 return keep
main=modal('main')
compare=modal('compare')
def difference(a,b):
 return max(abs(x-y) for x,y in zip(a,b))
grid=max(difference(main[k],v) for k,v in compare.items())
for L,d,w,c in list(main):
 if c==0:main[L,d,w,-1]=[(a+2*b+2*c)/5 for a,b,c in zip(*(main[L,d,w,j] for j in range(3)))]
records=[((L,d,w,c,0),row) for (L,d,w,c),row in main.items()]
check={'grid_discrepancy':grid,'direct_discrepancy':0}
for line in (root/'direct.txt').open():
 wrap,amp,ch,*u=line.split()
 w=int(wrap);a=float(amp);c=int(ch);row=list(map(float,u))
 if a==0:check['direct_discrepancy']=max(check['direct_discrepancy'],difference(main[10,3,w,c],row))
 else:records.append(((10,3,w,c,a),row))
random.Random(213).shuffle(records)
with open('records.txt','w') as out,open('key.txt','w') as labels:
 for key,data in records:
  print(*key,file=labels)
  print(*data,file=out)
with open('verification.json','w') as out:json.dump(check,out,indent=2)
assert max(check.values())<1e-10,check
