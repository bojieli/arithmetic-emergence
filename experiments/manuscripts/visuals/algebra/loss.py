"""Exact illustrative row of a Z3 x Z5 projector. Draw the inverse pairing and two-moment reconstruction."""
import sys
from pathlib import Path
from math import isqrt
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'overview'))
import draw as g
from draw import text,box,line,N,R,T,BG,gray,rule,soft,sand
g.here=Path(__file__).resolve().parent
K={(a,b):3*(a==0)+5*(b==0)-2 for a in range(3) for b in range(5)}
assert all(K[a,b]==K[-a%3,-b%5] for a,b in K)
assert sum(K.values())==0 and sum(x*x for x in K.values())==90
# Remove one 3, one pair of 1s and one pair of -2s.
loss={(1,0),(0,1),(0,4),(1,1),(2,4)}
seen=Counter(v for k,v in K.items() if k not in loss and k!=(0,0))
odd=[x for x,n in seen.items() if n%2]
assert odd==[3]
seen.update(odd)
s=-(6+sum(seen.elements()))//2
q=(90-36-sum(v*v for v in seen.elements()))//2
root=isqrt(2*q-s*s)
x,y=(s-root)//2,(s+root)//2
assert (s,q,x,y)==(-1,5,-2,1)
seen.update([6,x,x,y,y])
assert seen==Counter(K.values())
print('full counts, half deficits, recovered values',seen,s,q,odd+[x,x,y,y])
g.start(1190,'Recovering five lost readings','Exact toy example with 15 states and 5 losses')
def stage(y,n,txt):
    box(43,y-26,97,y+26,T,12)
    text(70,y,str(n),35,BG)
    text(118,y,txt,38,N,'bold','lm')
def row(y,seq):
    for j,v in enumerate(seq):
        pos=512+(j-(len(seq)-1)/2)*103
        col=T if v!='?' else R
        box(pos-45,y-34,pos+45,y+34,soft if col==T else sand,14)
        text(pos,y,v,37,col)
stage(225,1,'Pair inverse operations')
text(46,291,'Set aside the source value 6. Inverses read alike.',33,N,'normal','lm')
row(370,['−2','−2','−2','−2','−2','−2','1','1','3'])
for j in range(4):
    p=512+(2*j-4)*103
    line(p,418,p,428,T,4);line(p,428,p+103,428,T,4);line(p+103,428,p+103,418,T,4)
text(923,431,'?',40,R)
text(50,487,'The lone 3 needs a partner. Add a 3 and the source 6.',33,N,'normal','lm')
line(44,535,980,535)
stage(589,2,'Use the two known totals')
for j,(tag,a,b,k) in enumerate([('Sum','0','2','−2'),('Sum of squares','90','80','10')]):
    if not j:
        for xx,t in [(48,'Full list'),(577,'Target'),(758,'So far'),(969,'Missing')]:
            text(xx,661,t,31,gray,'bold','lm' if xx==48 else 'rm')
    text(48,721+62*j,tag,35,N,'normal','lm')
    for xx,v in [(577,a),(758,b),(969,k)]:
        text(xx,721+62*j,v,38,R if xx==969 else N,'bold','rm')
line(44,832,980,832)
stage(888,3,'Find the two missing pairs')
text(512,954,'Halve each missing total for the pairs (x, x) and (y, y).',34,N,'normal')
text(512,1016,'x + y = −1             x² + y² = 5',42,N,'bold')
row(1112,['−2','−2','1','1'])
g.save('loss')
