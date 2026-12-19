from predict import *
from cmath import phase,exp
from math import pi,cos
def spec(u,val):
 peak,_=project(u)
 ids=range(ceil((peak-15)/step),floor((peak+15)/step)+1)
 out={}
 for w in [.1,.2,.3,.4]:
  def weight(i):
   x=i*step-peak
   return exp(-1j*w*x)*(.5+.5*cos(pi*x/15))
  coeff=[weight(i) for i in ids]
  def ft(y):return sum(x*c for x,c in zip(y,coeff,strict=True))
  z=ft(u[i] for i in ids)
  dz=ft((u[i+1]-u[i-1])/(2*step) for i in ids)/z
  v=ft(val[i] for i in ids)/z
  t=-v.imag/dz.imag
  out[w]=dict(delay=t,gain=v.real+t*dz.real,raw=-phase(1+v)/w,condition=abs(dz.imag))
 return out
def study(w,key):
 u,parts=setup(w)
 pred=json.loads(Path('forecast.json').read_text())
 k={'base':1.,'null':pred['null'],'tanh':2/3}[key]
 q=trace(parts,k)
 p=load(f'{key}-{w}-.0002')[0];n=load(f'{key}-{w}--.0002')[0]
 v=[(a-b)/.0004-s for a,b,s in zip(p,n,u)]
 _,score=project(u)
 obs=score(v);theory=score(q)
 err=score([a-b for a,b in zip(v,q)])
 synthetic=[0.]+[1.e-6*u[i]-3.e-7*(u[i+1]-u[i-1])/(2*step) for i in range(1,len(u)-1)]+[0.]
 control=spec(u,synthetic)
 control_error=max(abs(z['delay']/3.e-7-1) for z in control.values())
 freq=spec(u,v)
 signed=[z['delay'] for z in freq.values()]
 record=dict(measured=obs,predicted=theory,trace_error=err['norm']/theory['norm'],
    shift_error=abs(err['delay'])/sum(map(abs,pred[str(w)]['components'])),resolved=freq,
    phase_span=max(signed)-min(signed),synthetic_error=control_error)
 print(w,key,*[round(z*1e6,6) for z in [theory['delay'],obs['delay'],*signed]],record['trace_error'])
 return record
def main():
 data={}
 for w in (3,2,4):
  data[w]={law:study(w,law) for law in ['tanh','null','base']}
 Path('summary.json').write_text(json.dumps(data,indent=1))
if __name__=='__main__':main()
