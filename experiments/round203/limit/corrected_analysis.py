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
def main():
 raw={i:evaluate(i) for i in range(len(design['cases'])) if Path(f'coefficient{i}.bin').exists()}
 cases=design['cases'];scores=[];changes=[]
 index={(c['side'],c['scale'],c['sub'],c['index']):i for i,c in enumerate(cases)}
 for i,z in raw.items():
  c=cases[i];key=c['side'],c['scale'],c['sub'];j=c['index']
  for d,val in z.items():
   if j:
    b=raw[index[key+(0,)]][d]
    full=val['full']/b['full'];blend=val['blend']/b['blend'];D=blend/full
    scores.append(dict(i=i,d=d,D=D,full=full,blend=blend,small=abs(full)<.05,errors={k:abs(D-c[k]) for k in ('clock','constant','bond')}))
   if i!=index[(c['side'],4,4,j)]:continue
   b=raw[index[(c['side'],4,4,0)]][d]
   for name in ('full','blend'):
    row=dict(i=i,d=d,law=name,side=c['side'],index=j,signal=val[name],static=b[name],uniform=(val['uni_'+name]-val[name])/b[name])
    for k,h,t in [('coarse',1,4),('medium',2,4),('fine',4,4),('half',2,8)]:
     if (c['side'],h,t,j) in index and index[(c['side'],h,t,j)] in raw:row[k]=raw[index[(c['side'],h,t,j)]][d][name]
    row['space_error']=abs((row['medium']-val[name])/b[name])
    if 'half' in row:row['time_error']=abs((row['half']-row['medium'])/b[name])
    changes.append(row)
 checks={}
 for k in ('space_error','time_error','uniform'):
  x=[abs(v[k]) for v in changes if k in v]
  if x:checks[k]=dict(maximum=max(x),median=statistics.median(x),count=len(x),over=sum(y>=.005 for y in x))
 summary={}
 for side in (120,150):
  for typ in ('absolute','fraction'):
   w=[q for q in scores if cases[q['i']]['scale']==4 and cases[q['i']]['side']==side and cases[q['i']]['match']==typ]
   if w:summary[str(side)+typ]={k:dict(passed=sum(x['errors'][k]<.1 for x in w),n=len(w),median=statistics.median(x['errors'][k] for x in w)) for k in ('constant','clock','bond')}
 print(checks,summary)
 Path('corrected_results.json').write_text(json.dumps(dict(cases=raw,scores=scores,changes=changes,checks=checks,summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
