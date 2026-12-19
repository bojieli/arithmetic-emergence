from common import *
def rows(file):return [list(map(float,row.split())) for row in open(file)]
def matrix():
 bank={tuple(map(int,z[:6])):z[6:] for z in rows('bank.txt')}
 assert len(bank)==450
 def parity(key,odd=False,A=12):
  x,y=[bank[A,*key,k] for k in range(2)]
  return [(a+(-b if odd else b))*.5 for a,b in zip(x,y)]
 return {k:parity(k) for k in cases},{k:parity(k,True) for k in cases},{k:parity(k,A=60) for k in product(D,(1,3,12),(120,),(0,))}
def distance(u,v,lo=3,hi=80,step=1):return max(abs(u[j]-v[j]) for j in range(lo,hi+1) if j%step==0)
