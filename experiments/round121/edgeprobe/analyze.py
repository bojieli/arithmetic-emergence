from cases import *
from pathlib import Path
from array import array
from statistics import fmean
from cmath import phase
import json
c2=.04*(25+K)
times=range(33,41)
omega=design(2,False)[1]
def forecasts(d,amp):
 J=strength(amp)
 g=.001*J/(4*pi*c2*d)
 lag=fmean(.2*k for k in times)
 return dict(J=J,lapse=g,phase=-omega*g*lag,slope=omega*g*lag/d,
   centroid=-.5*g*fmean((.2*k)**2 for k in times)/d)
def read(key):
 rows=trials(key)
 recorded=[tuple(map(int,l.split()[1:])) for l in Path(rule+'-'+key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert recorded==rows
 out={}
 with open(rule+'-'+key+'.bin','rb') as f:
  for d,m,s in rows:
   u=array('d')
   u.fromfile(f,41*11)
   if sys.byteorder!='little':u.byteswap()
   out[d//5,m,s]=[u[k*11:k*11+11] for k in range(41)]
  assert not f.read()
 return out
def aperture(row,pos):
 j=2+3*(pos+1)
 return complex(row[j],row[j+1])
def measure(data,d,mode,paired):
 def F(m,t,x):
  a=aperture(data[d,m,1][t],x)
  if paired:a=(a-aperture(data[d,m,-1][t],x))*.5
  return a
 def ratio(t,x):return F(mode,t,x)/F(0,t,x)
 def shift(t,x):return -phase(ratio(t,x)/ratio(0,x))
 def center(m,t):
  v=data[d,m,1][t]
  if not paired:return v[1]/v[0]
  b=data[d,m,-1][t]
  return (v[1]+b[1])/(v[0]+b[0])
 out=[]
 for t in range(41):
  out.append(dict(phase=shift(t,0),slope=(shift(t,1)-shift(t,-1))*.25,
    centroid=(center(mode,t)-center(0,t))-(center(mode,0)-center(0,0)),
    relative_amplitude=abs(F(mode,t,0))/abs(F(mode,0,0)),ratio=abs(ratio(t,0))))
 mean={k:fmean(out[t][k] for t in times) for k in out[0]}
 return dict(mean=mean,records=out)
def study(key):
 data=read(key)
 n,T,a,g,b=cases[key]
 out=[]
 for d,mode,s in data:
  if not mode or s!=1:continue
  raw=measure(data,d,mode,False)
  paired=measure(data,d,mode,True)
  pred=forecasts(d,a)
  ratios={k:paired['mean'][k]/pred[k] for k in ('phase','slope','centroid')}
  baseline=data[d,1,0]
  leakage=max(abs(aperture(baseline[t],0))/abs(aperture(data[d,0,1][t],0)) for t in range(41))
  field=fmean(baseline[t][7]/e[t%4] for t in times)
  record=dict(key=key,d=d,mode=mode,raw=raw,paired=paired,prediction=pred,ratios=ratios,
    leakage=leakage,mean_field=field,field_ratio=field*.001/pred['lapse'])
  print(key,d,mode,'raw',raw['mean']['phase'],'paired',paired['mean']['phase'],'ratios',ratios,'leakage',leakage,'field_ratio',record['field_ratio'],flush=True)
  out.append(record)
 Path(rule+'-'+key+'.json').write_text(json.dumps(out,indent=1))
 return out
def summary():
 data={}
 for key in cases:
  for row in json.loads(Path(rule+'-'+key+'.json').read_text()):data[key,row['d'],row['mode']]=row
 def signals(k,d=40,m=1,which='paired'):return data[k,d,m][which]['mean']
 result={}
 for quantity in ['phase','slope','centroid']:
  def f(k,d=40,m=1,which='paired'):return signals(k,d,m,which)[quantity]
  ref=f('main')
  result[quantity]=dict(reference=ref,
    positive_over_pair=f('main',which='raw')/ref,zero_over_pair=f('off')/ref,
    even_over_pair=((ref+f('reverse'))*.5-f('off'))/ref,
    neutral_only=f('main',m=2)/ref,charged_only=f('main',m=3)/ref,
    halfsource_scaled=4*f('halfsource')/ref,
    controls={k:f(k)/ref for k in ('large','sign','halfprobe','early','late')},
    distance_scaled={d:(d/40)**(1 if quantity=='phase' else 2)*f('main',d)/ref for d in (32,40,48)})
 print(result,flush=True)
 Path(rule+'-summary.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':
 rule=sys.argv[1]
 for key in sys.argv[2:] or [*cases,'summary']:
  if key=='summary':summary()
  else:study(key)
