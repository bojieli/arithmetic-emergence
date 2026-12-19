from array import array
from pathlib import Path
from math import sqrt,pi
from statistics import mean
import json,sys
def rms(a):return sqrt(mean(x*x for x in a))
def analyze(N):
 m=N//2+1;L=256*3*m
 X=array('d')
 with open(str(N)+'.bin','rb') as f:
  X.fromfile(f,12*L)
  assert not f.read()
 if sys.byteorder!='little':X.byteswap()
 out=[]
 for mode in range(3):
  for size,amp in enumerate([.1,1.]):
   offset=L*(4*mode+2*size)
   samples=[]
   for j in [1,2,3]:
    for i in range(1,101):
     r=.2*sqrt(j)*i
     if not 6-1e-12<=r<=18+1e-12:continue
     vals=[];demod=[]
     for n in range(1,257):
      p=offset+((n-1)*3+j-1)*m+i
      y=(X[p]-X[p+L])/(2*amp)
      vals.append(y)
      demod.append(y*(-1 if X[p+L]<0 else 1))
     th=1/(4*pi*1.01*r)
     averages=[mean(vals[k:k+40])/th for k in [0,40,80,120,160,216]]
     samples.append(dict(j=j,i=i,r=r,y=averages[-1],demod=mean(demod[-40:])/th,averages=averages,peak=max(map(abs,vals[-40:]))/th))
   a=[v['y'] for v in samples]
   b=[v['demod'] for v in samples]
   entry=dict(N=N,mode=mode,amp=amp,mean=mean(a),rms=rms(x-1 for x in a),maximum=max(abs(x-1) for x in a),demod=mean(b),samples=samples)
   print(N,mode,amp,*[round(entry[k],7) for k in ['mean','rms','maximum','demod']],*[round(mean(q['averages'][i] for q in samples),4) for i in (0,2,4)])
   out.append(entry)
 return out
out=analyze(400)+analyze(600)
for i in range(6):
 print(i,'size change',max(abs(x['y']-y['y']) for x,y in zip(out[i]['samples'],out[i+6]['samples'])))
Path('results.json').write_text(json.dumps(out,indent=1))
