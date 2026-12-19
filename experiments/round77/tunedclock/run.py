from design import *
from itertools import accumulate
def slope(x,y):
 a=statistics.fmean(x);b=statistics.fmean(y)
 return sum((u-a)*(v-b) for u,v in zip(x,y))/sum((u-a)**2 for u in x)
def score(i,c):
 raw=[list(map(float,line.split())) for line in Path(f'packet{i}.txt').read_text().splitlines()]
 assert len(raw)==c['steps']//8+1 and all(len(t)==16 and t[0]==i and t[1]==8*j and all(map(isfinite,t)) for j,t in enumerate(raw))
 drift=max(abs(r[2]-A) for r in raw)
 if c['amp']==0:return dict(i=i,drift=drift,empty=max(abs(t) for r in raw for t in r[4:]))
 t=[r[1]*h for r in raw]
 w=[r[3] for r in raw]
 d=list(accumulate((remainder(y-x,c['n']*.2) for x,y in zip(w,w[1:])),initial=w[0]))
 z=[complex(*r[4:6]) for r in raw]
 steps=[-cmath.phase(y*x.conjugate()) for x,y in zip(z,z[1:])]
 phase=list(accumulate(steps,initial=0.))
 v=slope(t,d);w=slope(t,phase);wc=c['frequency']-c['q']*v/h
 track=dict(v=v,delta=d[-1]-d[0],excursion=max(abs(x-d[0]) for x in d))
 clock=dict(w=w,pred=c['moving'],pred_observed_v=wc,error=w/c['moving']-1,error_observed_v=w/wc-1,
            turns=phase[-1]/tau,max_step=max(map(abs,steps)),min_amp=min(map(abs,z))/abs(z[0]),last_amp=abs(z[-1])/abs(z[0]),
            rms=sqrt(statistics.fmean((p-c['moving']*s)**2 for p,s in zip(phase,t))))
 energies={}
 for key,j in [('positive',6),('remainder',7),('signed',8)]:
  e=[r[j] for r in raw];core=[r[j+3] for r in raw];frac=[a/b for a,b in zip(core,e) if b!=0]
  energies[key]=dict(start=e[0],end=e[-1],lo=min(e),hi=max(e),core_lo=min(core),core_hi=max(core),core_end=core[-1],
    min_frac=min(frac) if frac else None,frac_end=core[-1]/e[-1] if e[-1]!=0 else None,ratio=e[-1]/e[0] if e[0]!=0 else None,
    excursion=max(abs(x/e[0]-1) for x in e) if e[0]!=0 else None)
 spread={}
 for key,j in [('transverse',12),('axial',14)]:
  a=[sqrt(r[j]/r[6]) for r in raw]
  spread[key]=dict(start=a[0],end=a[-1],growth=a[-1]/a[0],max=max(a))
 spread['concentration']=min(r[15]/r[6] for r in raw)
 transport=(abs(track['delta'])>=40 and abs(v-c['speed'])<.05) if c['q'] else track['excursion']<1
 loc=all(energies[k]['min_frac']>=.5 for k in ['positive','remainder']) and energies['remainder']['excursion']<=.25
 reliable=clock['min_amp']>=.1 and clock['max_step']<.9*pi and clock['turns']>=3 and abs(clock['error'])<.05
 return dict(i=i,config=c,drift=drift,track=track,clock=clock,energies=energies,spread=spread,transport=transport,localized=loc,reliable=reliable,passes=transport and loc and reliable)
def main():
 a=cases();assert a==json.loads(Path('cases.json').read_text())
 rows=[score(i,c) for i,c in enumerate(a) if Path(f'packet{i}.txt').exists()]
 for y in rows:
  if y['i']==10:print(y);continue
  e=y['energies'];p=y['clock']
  print(y['i'],y['transport'],y['localized'],y['reliable'],*[round(x,5) for x in [y['track']['v'],p['turns'],p['error'],p['error_observed_v'],p['min_amp'],e['remainder']['min_frac'],e['remainder']['excursion'],e['signed']['start'],e['signed']['end'],y['spread']['transverse']['growth'],y['spread']['axial']['growth']]])
 Path('results.json' if len(rows)==11 else 'partial.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
