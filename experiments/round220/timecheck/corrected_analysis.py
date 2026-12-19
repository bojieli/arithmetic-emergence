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
 assert len(z)==4*(8*x['scale']*x['sub']+1)
 out={}
 for j,d in enumerate(stations):
  modes={};scale=.032**2*p['rho']*p['W']/action(x['scale'])
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   label='IS'[b]+'IS'[a]
   modes.setdefault(label,[]).append(scale*p['reception'][a][l]*math.fsum(t[k]*(p['W'] if k>=6 and jj<len(z)//4-1 else 1.) for jj,t in enumerate(z[j::4])))
  out[d]=dict(modes=modes,blend=sum(modes['II']),full=sum(map(sum,modes.values())),uni_blend=modes['II'][0],uni_full=sum(a[0] for a in modes.values()))
 return out

src=json.loads(Path('corrected_input.json').read_text())['cases']
settings=json.loads(Path('previous.json').read_text())['cases']
lookup={(x['side'],x['index']):src[str(i)] for i,x in enumerate(settings) if x['scale']==4}
def main():
 z={(x['side'],x['index'],x['sub']):evaluate(i) for i,x in enumerate(design['cases'])}
 rows=[]
 for (side,j),y in lookup.items():
  for d,v in y.items():
   for k in ('full','blend'):
    scale=abs(lookup[side,0][d][k])
    x=v[k];a=z[side,j,8][int(d)][k]
    r=dict(side=side,index=j,d=int(d),law=k,original=x,half=a,flip=x*a<0,scale=scale,error=abs(a-x)/scale,estimate=4*abs(a-x)/(3*scale))
    if (side,j,16) in z:
     b=z[side,j,16][int(d)][k]
     r.update(quarter=b,second=abs(a-b)/scale,order=math.log2(abs((a-x)/(b-a))),quarter_flip=a*b<0)
    rows.append(r)
 w=[x['order'] for x in rows if 'order'in x and x['error']>1e-4]
 checks=dict(count=len(rows),maximum=max(x['error'] for x in rows),fails=sum(x['error']>=.005 for x in rows),flips=sum(x['flip'] or x.get('quarter_flip',False) for x in rows),estimate=max(x['estimate'] for x in rows))
 summary=dict(eligible=len(w),minimum=min(w),maximum=max(w),fails=sum(not 1.8<=x<=2.2 for x in w))
 print(checks,summary)
 Path('corrected_results.json').write_text(json.dumps(dict(rows=rows,checks=checks,summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
