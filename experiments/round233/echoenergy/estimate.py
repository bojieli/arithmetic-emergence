from math import comb
import json,math
from pathlib import Path
r=1+.04*(.2*math.log(84.79318771573914)-.8)
h=.025
def pulse(x):
 return [1]+[(y-z)/.08 for y,z in zip(x[4:124],x[124:],strict=True)]
def D(u,j):
 return .5*(u[4*j-1]-r*u[4*j+1]+(r-1)*u[4*j])
def energy(u,n,kind):
 def weight(j):
  return [1,1-j/(n+1),comb(2*n,n-j)/comb(2*n,n)][kind]
 return sum(2*(-1)**(j+1)*weight(j)*D(u,j)/j for j in range(1,n+1))/(8*h*h)
if __name__=='__main__':
 data=[]
 for line in open('../../round227/joint/fresh.jsonl'):
  u=pulse(json.loads(line))
  data.append([energy(u,n,kind) for n in (9,19,29)for kind in range(3)])
 Path('estimates.json').write_text(json.dumps(data))
