import math
from pathlib import Path
def check():
 data=[list(map(float,row.split())) for row in Path('validate.txt').read_text().splitlines()]
 errs=[]
 for m,offset in [(5,0),(25,6)]:
  X,Y,W=(50,5,5) if m==5 else (5,5,50)
  def idx(x,y,w,r):
   return (((x%X)*Y+y%Y)*W+w%W)*5+r%5
  def source(x,y,w,r):
   return x*5+r if m==5 else w*25+x*5+r
  neighbors=[]
  ref=[]
  for x in range(X):
   for y in range(Y):
    for w in range(W):
     for r in range(5):
      ref.append(source(x,y,w,r))
      neighbors.append([[idx(x+s,y,w,r) for s in (-b,b)]+[idx(x,y+s,w,r+x*s) for s in (-b,b)]+[idx(x,y,w+s,r) for s in (-b,b)] for b in [1,5]])
  x,z=([data[offset][2*i+a] for i in ref] for a in (0,1))
  err=0
  for tick in range(1,11):
   z,x=x,[2*u-z[i]+.04*(.25*(sum(x[j] for j in short)-6*u)+sum(x[j] for j in long)-6*u-u+.1*u*math.log(max(1e-100,u*u))) for i,(u,(short,long)) in enumerate(zip(x,neighbors))]
   if tick%2==0:err=max(err,max(abs(u-data[offset+tick//2][2*j]) for u,j in zip(x,ref)))
  assert err<1e-11
  errs.append(err)
 return errs
if __name__=='__main__':print(check())
