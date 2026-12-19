from run import *
from extra import extra
def xy(r,p,d):
 x,y=(p*h,0.) if d==0 else (0.,p*h)
 a=[1.+0j]*5
 for _ in range(300):
  b=[(4+2*cos(y+tau*r*i/5))*a[i]+cmath.exp(1j*x)*a[(i+1)%5]+cmath.exp(-1j*x)*a[(i-1)%5] for i in range(5)]
  z=sqrt(sum(abs(t)**2 for t in b))
  a=[t/z for t in b]
 return K*(8-z)+4*sin(p*.5)**2
def predict(c):
 q=c['q'];s=c['width'];r=c['r'];e=.001
 transverse=[(xy(r,e,d)+xy(r,-e,d)-2*xy(r,0,d))/e**2 for d in [0,1]]
 def omega(x,l=0):return angle(c['base']+l+lam(x*h))/.8
 def curv(x):
  a=(omega(x,e*1e-2)-omega(x,-e*1e-2))/(2*e*1e-2)
  return [z*a for z in transverse]+[(omega(x+e)+omega(x-e)-2*omega(x))/e**2]
 x=q/h
 def group(z):return (omega(z+e)-omega(z-e))/(2*e)
 def energy(z):
  prev=previous(c['base']+lam(z*h))
  # Centered velocity for the Floquet eigenvector, weight plus instantaneous bond energy.
  return (prev.imag/h)**2+c['base']+lam(z*h)
 D=curv(x)
 spread=(sum(curv(x+e))-sum(curv(x-e)))/(2*e)
 dw=(log(energy(x+e))-log(energy(x-e)))/(2*e)
 # The launch excites two frequency signs. Incident weight also includes initial projection.
 def gain(z):
  p=previous(c['base']+lam(z*h))
  w=complex(*c['previous'])*cmath.exp(1j*(z-x)*h*c['speed'])
  return abs((w-p)/(p.conjugate()-p))**2
 dg=(log(gain(x+e))-log(gain(x-e)))/(2*e)
 v=c['speed']+(spread+2*D[2]*(dw+dg))/(4*s*s)
 t=[i*h for i in range(0,c['steps']+1,8)]
 diff=[.5*sum(atan(z*u/s**2) for z in D) for u in t]
 rate=c['frequency']-x*v+slope(t,diff)
 return dict(v=v,rate=rate,curvature=D,speed_corr=v-c['speed'],phase_correction=diff[-1],rate_correction=slope(t,diff))
if __name__=='__main__':
 y=[]
 for i,c in enumerate(cases()+extra()):
  if c['r']==0 or c['amp']==0 or not Path(f'packet{i}.txt').exists():continue
  a=score(i,c);p=predict(c)
  rate=a['clock']['w'];v=a['track']['v']
  y.append(dict(i=i,**p,v_observed=v,rate_observed=rate,relative_rate_error=rate/p['rate']-1))
  print(i,'predicted',round(p['v'],6),round(p['rate'],6),'observed',round(v,6),round(rate,6),'rate err',round(rate/p['rate']-1,6))
 if len(y)==17:Path('diffraction.json').write_text(json.dumps(y,indent=2)+'\n')
