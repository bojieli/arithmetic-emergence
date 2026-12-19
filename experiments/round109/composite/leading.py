"""Zero-operand coefficient and a conservative rational enclosure of the sign."""
from zero import *
from fractions import Fraction as Q
def estimate(N):
 L=lambda k:4*K*math.sin(math.pi*k/N)**2+4*math.sin(5*math.pi*k/N)**2
 d0=2+tau*(.2*math.log(A)-.8-modes(9,N,10)[0])
 h=20*tau*(tau*K)**3/(40*V**2)
 result={}
 for k,j in [(3,1),(13,9)]:
  bracket=2*K*d0-(8*(1+K)+L(4)+L(j))*tau*K
  g=20*tau*gamma*(1-L(k)/C)*(tau*gamma*K*K/C)/4*bracket
  result[k]=dict(local=-h,extra=g,total=g-h)
 return result
def rigorous():
 # Uses .2089<K<.209, F'(U)>0, 35<V<36, pi<22/7.
 k=Q(2089,10000);hi=Q(209,1000);t=Q(1,25);g=Q(1,1000)
 u=4*hi*(Q(13*22,7*80))**2+4*(Q(15*22,7*80))**2
 d=2-t*8*(1+hi)
 br=2*k*d-16*(1+hi)*t*hi
 added=20*t*g*(1-u/Q(29,2))*(t*g*k*k/(12*(1+hi)))/4*br
 local=20*t*(t*hi)**3/(40*35**2)
 assert u<Q(161,100) and br>Q(51,100)
 assert added>Q(109,10**13)>Q(96,10**13)>local
 return dict(lambda_upper=float(u),bracket_lower=float(br),added_lower=float(added),local_upper=float(local))
if __name__=='__main__':
 results={'N80_bounds':rigorous(),'N40':estimate(40),'N80':estimate(80),'N160':estimate(160)}
 Path('leading.json').write_text(json.dumps(results,indent=1)+'\n')
 print(results)
