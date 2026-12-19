import math,pathlib,subprocess as sp,tempfile
from collections import Counter
def solve(k):
 counts=Counter(x*x+y*y+z*z for x in range(-k,k+1) for y in range(-k,k+1) for z in range(-k,k+1))
 counts.pop(0)
 roots=[(math.sqrt(s),v/math.sqrt(s)) for s,v in counts.items()]
 def f(c):return math.fsum(w*math.exp(-c*r) for r,w in roots)-c
 a,b=1,4
 for _ in range(60):
  c=(a+b)/2
  if f(c)>0:a=c
  else:b=c
 return c
with open('c.txt','w') as out:
 for k in (4,8,16,24):
  c=solve(k)
  print(k,c,file=out)
with tempfile.TemporaryDirectory() as d:
 src=pathlib.Path('green.cpp').read_text().replace('D/(N*N)',f'{c*c}*D/(N*N)').replace('for(int j=0;j<4;j++)','for(int j=0;j<1;j++)').replace('j<8;j++','j<8;j+=4')
 f=pathlib.Path(d)/'cancel.cpp'
 f.write_text(src)
 sp.run(['c++','-std=c++17','-O3',f,'-o',f.with_suffix('')],check=True)
 with open('corrected.txt','w') as out:sp.run([f.with_suffix('')],stdout=out,check=True)
src=pathlib.Path('full.py').read_text().replace('(25+K)/pow(W',f'{c*c}*(25+K)/pow(W').replace('for(int i:{0,1,2})','for(int i:{1})').replace('full.txt','full_corrected.txt')
exec(src)
