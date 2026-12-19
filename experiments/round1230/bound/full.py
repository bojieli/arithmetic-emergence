import math as f
R=24
c=f.sqrt(.95)
m1=f.sqrt((1-f.cos(2*f.pi/5))/4)
from numpy import roll,eye,diag,arange,cos,linalg
mc=f.sqrt(linalg.eigvalsh((diag(4-2*cos(2*f.pi*arange(5)/5))-roll(eye(5),1,axis=1)-roll(eye(5),-1,axis=1))/8)[0])
def whole(m,T):
 L=2*R
 j=f.sqrt(T*T-(L/c)**2); z=m*j
 A=m/(2*c)*f.sqrt(2/(f.pi*z))*(f.sqrt(1+1/(4*z*z))+1/(2*z))
 return (1+min(1.,A*L*(T+L/c)/j))/2
if __name__=='__main__':
 for m in (m1,mc):
  for T in (256,2000):print(m,T,whole(m,T))
