from itertools import permutations
from collections import Counter
I=tuple(range(9))
C=I[3:]+I[:3]
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i)for i in I)
def orbit(a):
 l=[0]
 for i in l:
  for j in [a[i],C[i]]:
   if j not in l:l.append(j)
 return len(l)
def tag(a):return [I,C,inv(C)].index(mul(a,mul(a,a)))
central=[p for p in permutations(I)if mul(p,C)==mul(C,p)]
connected=[p for p in central if orbit(p)==9]
print(len(central),len(connected),Counter(map(tag,connected)))
assert len(central)==162 and len(connected)==54
reps=[]
for s in range(3):
 group={p for p in connected if tag(p)==s}
 a=min(group);reps.append(a)
 assert len(group)==18 and {mul(mul(p,a),inv(p)) for p in central}==group
 assert all(tag(inv(p))==(-s)%3 for p in group)
def series(R):
 # exact power moments using common denominator for k and J
 k=20890894205034952; J=64*10**17+63*k
 neg=inv(R)
 p=Counter({(0,0,0,0):1})
 for n in range(11):
  yield tuple(p[0,0,w,z] for w in (0,1,5)for z in (0,3,6))
  if n==10:return
  d=Counter()
  for (x,y,w,z),v in p.items():
   for j,c in [(1,k),(-1,k),(5,J),(-5,J)]:
    t,w2=divmod(w+j,10)
    d[(x+j)%18,y,w,z]+=v*c
    d[x,(y+j)%18,w,(z+3*j*x)%9]+=v*c
    d[x,y,w2,[I,R,neg][t][z]]+=v*c
  p=d
data=[list(series(a))for a in reps]
for j in range(9):
 pairs=[]
 for a,b in [(0,1),(1,2)]:
  pairs.append(next((i for i in range(11) if data[a][i][j]!=data[b][i][j]),None))
 print((0,1,5)[j//3],(0,3,6)[j%3],pairs)
assert data[0][6][0]-data[1][6][0]==2*(64*10**17+63*20890894205034952)**6
assert all(a[:3]==b[:3]for a,b in zip(*data[1:]))
for R in connected:
 for z in I:
  for w in range(10):
   for j in (-1,1):
    t,w2=divmod(w+j,10)
    a=[I,R,inv(R)][t][z]
    t2,w3=divmod((-w)%10-j,10)
    b=[I,inv(R),R][t2][R[z] if w else z]
    assert w3==(-w2)%10 and b==(R[a] if w2 else a)
