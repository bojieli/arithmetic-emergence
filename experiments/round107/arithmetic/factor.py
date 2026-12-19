from run import *
from math import comb
def ratio(e):
 return sum(6*2.**(3-n)*comb(n,(n-3)//2)/(n*(n-1))*(e/U)**(n-3) for n in range(3,181,2))
def threshold(L,e):
 X,Y,G=pred(L,1,e,1,1,2)
 return sin(pi/10)/abs(G/X)/ratio(e)
if __name__=='__main__':
 for e in [5,10,20,40,60]:
  print(e,ratio(e),*[threshold(l,e)for l in [12,24,36,60,84]])
