from rotor import *
V,left,I,mul=graph(4)
def reduce(a):
 s=[]
 for j in a:
    if s and s[-1]==j^1:s.pop()
    else:s.append(j)
 return s
squares=[]
for dirs in product(range(4),repeat=4):
 p=0
 for j in dirs:p=left[p,j]
 if not p:
    assert not reduce(dirs)
    squares.append(dirs)
print('closed squares',len(squares),'all freely trivial')
def valid_row(word):
 return all(j!=k^1 for j,k in zip(word,word[1:]))
for n in range(2,7):
 count=examples=0
 # lower and left nonbacktracking paths from common origin, top/right sampled from valid endpoint choices
 for row in product(range(4),repeat=n):
    if not valid_row(row):continue
    for up in range(4):
      choices=[(up,[])]
      for x in row:
         nextlist=[]
         for last,out in choices:
           for a,b,c,d in squares:
              if a==x and d==(last^1) and (not out or out[-1]!=c):nextlist.append((b,out+[c^1]))
         choices=nextlist
      for last,out in choices:
          count+=1
          # two neighboring nonbacktracking rows remain close in tree; at interior edge incident vertical must equal previous inverse or current
          if up!=row[0] and out[0]!=up^1:examples+=1
 print(n,count,examples)
# In 3D all axis outgoing bonds share the same layer stiffness b(p_n g)
from sys import path
path.insert(0,'../../round718/mixing')
from cell import b
bh=1/(1/b).mean();ba=b.mean()
print('3D layer longitudinal transverse speeds',np.sqrt(bh),np.sqrt(ba))
print('axis speed',np.sqrt((bh+2*ba)/3),'offdiag',(bh-ba)/3)
