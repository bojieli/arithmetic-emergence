import json,math,cmath
from pathlib import Path
from functools import lru_cache
large=Path('original.cpp').exists()
N=20 if large else 10
M=N//2
K=.20890894205034952;e=.125;k=K*e**2;J=1+K-k;C=12*(1+K)
r=1+.04*(.2*math.log(84.79318771573914)-.8)
def first(twist):
 def lap(f,x,w):
  ans=0
  for s,t in [(1,k),(5,J)]:
   for n in [s,-s]:
    z,d=divmod(w+n,M)
    ans+=t*(2*f(x,w)-f((x+n)%N,w)-f((x+z*N//2*twist)%N,d))
  return ans
 def u(x,w):return math.cos(math.tau*x/N)
 @lru_cache(None)
 def y(x,w):return (u(x,w)-lap(u,x,w)/C)**5
 return 1-.02/r*(lap(u,0,0)+e**4*(y(0,0)-lap(y,0,0)/C))
lines=Path('raw.txt').read_text().splitlines()
count=list(map(int,lines[0].split()))
trial={int(s.split()[0]):list(map(float,s.split()[1:]))for s in lines[1:]}
print('walks',count,'difference',count[0]-count[1])
assert count[0]-count[1]==2*N*10*M*5
print('probe original, measured, corrected',(-.04 if large else -.08)*J/r,trial[-2][1],first(1)-first(0))
assert abs(trial[-2][1]-first(1)+first(0))<1e-14
print('active Δu,ΔV',trial[-1][1:3])
L=json.loads(Path('launch.json').read_text())[0][2]*.00032
def val(a,b):return cmath.exp(1j*a*math.tau/5)+cmath.exp(1j*(b*math.tau/5+.181))
errors=[]
for j in range(25):
 a,b=divmod(j,5);c=(a+2*b)%5;d=(a+3*b)%5
 z=complex(*trial[j][-2:])/L
 errors.append(abs(z-val(a*b%5,c*d%5)))
print('worst field disagreement and complex error',max(trial[j][0]for j in [-3,*range(25)]),max(errors))
assert max(errors)<.09 and max(trial[j][0]for j in [-3,*range(25)])<1e-12
