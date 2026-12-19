from launch import *
import math,struct,statistics,functools
stations=(-30,-24,24,30)
p=design['params']
@functools.lru_cache(None)
def action(R):
 total=0.
 for x in range(15*R+1):
  for y in range(x+1):
   for w in range(y+1):
    r=math.sqrt(x*x+y*y+w*w)/(5*R)
    if r>=3:break
    taper=1 if r<=2.5 else .5+.5*math.cos(2*math.pi*(r-2.5))
    wt=2**sum(i!=0 for i in (x,y,w))*(1 if x==w else 3 if x==y or y==w else 6)
    total+=wt*math.exp(-r*r)*taper*taper
 return total*.01**2*p['detector']
def evaluate(i):
 x=design['cases'][i]
 z=list(struct.iter_unpack('<12d',Path(f'coefficient{i}.bin').read_bytes()))
 assert len(z)==4*(8*x['dilation']*x['sub']+1)
 out={}
 for j,d in enumerate(stations):
  modes={};scale=.032**2*p['rho']*p['W']/action(x['scale'])
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   label='IS'[b]+'IS'[a]
   modes.setdefault(label,[]).append(scale*p['reception'][a][l]*math.fsum(t[k] for t in z[j::4]))
  out[d]=dict(modes=modes,blend=sum(modes['II']),full=sum(map(sum,modes.values())),uni_blend=modes['II'][0],uni_full=sum(a[0] for a in modes.values()))
 return out
