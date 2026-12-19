from launch import *
from itertools import combinations_with_replacement
def gap(N,k,r):
 q=2*pi/N
 a=modes(1)[0][0]+disp(q*k);b=modes(2)[2][0]+disp(q*(2*k-r))
 return 2*theta(a)-theta(b)
def cross(N,M,J):
 A,B,C,D=M,2*M-1,J,2*J-2
 pairs=[]
 for x,y in combinations_with_replacement((A,C),2):
  for z in [B,D]:pairs.append(x+y-z)
 for x,y in combinations_with_replacement((B,D),2):
  for z in [A,C]:pairs.append(x+y+z)
 return [min(r%N,-r%N) for r in pairs]
def schedule(n):
 M=round(pi/theta(disp(4*pi/n)))
 q=2*pi/n
 a=min((abs(gap(n,i,1)),i) for i in range(2,1+round(.028*n)))
 b=min((abs(gap(n,i,2)),i) for i in range(round(.16*n),round(.183*n)))
 bands=cross(n,a[1],b[1])
 return max(2*a[0],b[0])*M,n,a[1],b[1],M,sorted(bands),gap(n,a[1],1)*M,gap(n,b[1],2)*M
def survey():
 for target in range(250,1251,125):
  vals=[schedule(n) for n in range(target-60,target+61) if n%10==0]
  print(*min(vals))

