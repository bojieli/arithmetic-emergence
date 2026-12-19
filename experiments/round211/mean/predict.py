from math import cos,tau,pi,log
K=.20890894205034952;k=K/64;J=1+K-k;C=12*(1+K)
h=.02/(1+.04*(.2*log(84.79318771573914)-.8))
def predict(a,b,d,x0):
 def power(x,w):
  total=0
  for freq,shift,amp in [(1,a+b,.1),(2,2*b,.07)]:
   for j,wt in [(1,.8),(4,.2)]:
    for delta in (j,-j):
     wraps,w2=divmod(w+delta,10)
     for arg in [delta/50 if freq==1 else 0,delta*x*freq/5,wraps*shift/5+d*((w2==9)-(w==9))/4]:
      total+=wt*amp**2*(1-cos(tau*arg))
  return total*.5*.032*k
 y=power(x0,0)
 return h*(y+sum(c*(power(x0+s,0)+power(x0,s%10)-2*y)/C for j,c in [(1,k),(5,J)] for s in (j,-j)))
if __name__=='__main__':
 for i in range(25):print(i,*(predict(i//5,i%5,d,x) for d in range(2) for x in range(2)))
