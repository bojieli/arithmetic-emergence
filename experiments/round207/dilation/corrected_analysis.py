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
   modes.setdefault(label,[]).append(scale*p['reception'][a][l]*math.fsum(t[k]*(p['W'] if k>=6 and jj<len(z)//4-1 else 1.) for jj,t in enumerate(z[j::4])))
  out[d]=dict(modes=modes,blend=sum(modes['II']),full=sum(map(sum,modes.values())),uni_blend=modes['II'][0],uni_full=sum(a[0] for a in modes.values()))
 return out

def rms(values):
 u=list(values);return math.sqrt(sum(x*x for x in u)/len(u)) if u else None
def main():
 design.update(json.loads(Path('corrected.json').read_text()))
 cases=design['cases']
 exact=json.loads(Path('limit.json').read_text())
 index={(c['dilation'],c['scale'],(8 if c['dilation']==1 and c['scale']==4 else c['sub']),c['rotate'],c['index']):i for i,c in enumerate(cases)}
 affine={(x['index'],x['d']):x for x in exact[-1]}
 raw={i:evaluate(i) for i in range(len(cases)) if Path(f'coefficient{i}.bin').exists()}
 checks=dict(quadrature=[max(abs((a[k]-b[k])/exact[-1][i%4][k]) for i,(a,b) in enumerate(zip(x,y)) for k in ('full','blend')) for x,y in zip(exact,exact[1:])])
 rows=[];ratios=[];summary={}
 for L in (1,2,4,8):
  if not all(i in raw for k,i in index.items() if k[0]==L):continue
  for j in range(4):
   for d in stations:
    def data(r=4,t=8,a=1,b=j):
     return raw[index[(L,r,t,a,b)]][d]
    coeff=data()
    target=affine[j,d];scale=affine[0,d]
    for k in ('full','blend'):
     x=coeff[k]*L
     z=dict(dilation=L,index=j,d=d,law=k,signal=x,limit=target[k],error=(x-target[k])/scale[k],flip=x*target[k]<0,
      mesh=(x-data(2,16 if L==1 else 8)[k]*L)/scale[k],time=(data(2,16)[k]-data(2)[k])*L/scale[k],
      nonuniform=(coeff[k]-coeff['uni_'+k])*L/scale[k])
     if k=='full':z['spatial']=L*sum(sum(coeff['modes'][label]) for label in ('IS','SS'))/scale[k]
     if L==1:
      for g in (2,4):z[f'shift{g}']=(data(g,8,1)[k]-data(g,8,0)[k])/scale[k]
     rows.append(z)
    if j:
     a=coeff['full']/data(b=0)['full'];b=coeff['blend']/data(b=0)['blend']
     D=b/a
     ratios.append(dict(dilation=L,index=j,d=d,D=D,limit=target['D'],error=D-target['D'],small=abs(a)<.05 or abs(target['full']/scale['full'])<.05))
  w=[x for x in rows if x['dilation']==L];r=[x for x in ratios if x['dilation']==L]
  summary[str(L)]=dict(absolute=rms(z['error'] for z in w),ratio=rms(z['error'] for z in r),retained=rms(z['error'] for z in r if not z['small']),kept=sum(not z['small'] for z in r),
   nonuniform=rms(z['nonuniform'] for z in w),spatial=rms(z['spatial'] for z in w if 'spatial' in z),flips=sum(z['flip'] for z in w))
 for k in ('mesh','time','shift2','shift4'):
  w=[abs(y[k]) for y in rows if k in y]
  if w:checks[k]=dict(count=len(w),max=max(w),fails=sum(x>=.005 for x in w))
 print(checks,summary)
 Path('corrected_results.json').write_text(json.dumps(dict(cases=raw,rows=rows,ratios=ratios,checks=checks,summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
