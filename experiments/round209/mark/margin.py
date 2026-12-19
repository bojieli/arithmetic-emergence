import math,itertools
from pathlib import Path
exec(Path('score.py').read_text().split('for key,group')[0])
radius=math.sqrt(2.5)*h*(k+J)*.07*math.sin(math.pi/5)
def center(x):return [v-sum(x)/5 for v in x]
def decode(x):
 i,j=[min(range(5),key=lambda q:abs(read(x,m)-roots[q]))for m in (1,2)]
 return (i-3*j)%5*5+3*j%5
for key,group in itertools.groupby(Path('raw.txt').read_text().splitlines(),lambda l:l.split()[:3]):
 if key[0]!='10' or key[2]!='1':continue
 data=[center(list(map(float,l.split()[5:])))for l in group]
 for i,x in enumerate(data):
  y=min((v for v in data if v is not x),key=lambda v:math.dist(v,x))
  assert abs(math.dist(y,x)/2-radius)<1e-14
  for factor in [.99,1.01]:
   test=[a+factor*(b-a)/2 for a,b in zip(x,y)]
   assert (decode(test)==i)==(factor<1)
 print('gamma',key[1],'critical Euclidean radius',radius,'pairs checked',len(data))
