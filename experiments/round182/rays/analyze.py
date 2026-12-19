from timing import *
from array import array
pred={int(z):{int(b):val for b,val in row.items()} for z,row in json.loads(Path('prediction.json').read_text()).items()}
targets=(8,16,24)
planes=(8,14,20,26,32)
def geometric(z,b):
 o=dict(delay=pred[z][b],angle=c*(pred[z][b+2]-pred[z][b-2])/4)
 if z==20:o['slow']=(pred[22][b]-pred[18][b])/4
 return o
def unpack(key):
 trials=rows(key)
 recorded=[tuple(map(float,l.split()[1:])) for l in Path(key+'.log').read_text().splitlines() if l.startswith('trial ')]
 assert recorded==trials
 with open(key+'.bin','rb') as f:
  for width,m,sign,scale in trials[::2]:
   v=array('d')
   v.fromfile(f,301*490*2)
   if sys.byteorder!='little':v.byteswap()
   u={}
   for i in range(490):
    z,ax,b=zs[i//70],(i//35)%2,bs[i%35]
    u[z,ax,b]=[(v[490*k+i]-v[490*(301+k)+i])/(.0004*e[k%4]) for k in range(301)]
   yield width,m,u
  assert f.read()==b''
def flux(u,axis,b):
 t0=40/c
 x=range(ceil((t0-5)*5),floor((t0+5)*5)+1)
 y=u[20,axis,b]
 dt=[(y[k+1]-y[k-1])/.4 for k in x]
 def proj(p,m):return fsum(v*(p[k]-m[k])*.25 for k,v in zip(x,dt))
 return proj(u[20,axis,b+2],u[20,axis,b-2])/proj(u[22,axis,b],u[18,axis,b])
def study(key):
 out={}
 for wid,m,u in unpack(key):
  if m==0:
   free=u
   continue
  delays={label:timing(v,free[label],label[0]+20) for label,v in u.items()}
  for axis in (0,1):
   def even(z,b,k='fit'):
    return .5*(delays[z,axis,b][k]+delays[z,axis,-b][k])
   for b in targets:
    rec={}
    for z in planes:
     obs=dict(delay=even(z,b),angle=c*(even(z,b+2)-even(z,b-2))/4,
       peak=even(z,b,'peak_shift'),fixed=even(z,b,'fixed'),normalized=even(z,b,'normalized'),
       asym=.5*(delays[z,axis,b]['fit']-delays[z,axis,-b]['fit']))
     if z==20:
      obs['slow']=(even(22,b)-even(18,b))/4
      obs['flux']=.5*fsum(s*(flux(u,axis,s*b)-flux(free,axis,s*b)) for s in (-1,1))
     rec[z]=obs
    out[f'{wid}/{m}/{axis}/{b}']=rec
    print(key,wid,m,axis,b,*[round(rec[20][q]*1e6,6) for q in ('delay','angle','slow','flux')])
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 return out
def summary(allsets):
 out={}
 for name,rec in allsets['main'].items():
  wid,m,a,b=map(int,name.split('/'))
  if m==4:continue
  obs=rec[20]
  ratios={z:{k:rec[z][k]/val for k,val in geometric(z,b).items()} for z in planes}
  field=allsets['main'][f'{wid}/4/{a}/{b}'][20]
  o=dict(prediction_ratios=ratios,flux_ratio=obs['flux']/obs['angle'],
    monotone=all(rec[j]['delay']>rec[i]['delay'] for i,j in zip(planes,planes[1:])),
    asym=max(abs(v['asym']/v['delay']) for v in rec.values()),uniform=field['angle']/obs['angle'],
    uniform_slow=field['slow'])
  if wid==3:
   for k in keys[1:]:
    test=allsets[k][name][20]
    o[k]={q:test[q]*(4 if k=='half' else 1.)/obs[q] for q in ('delay','angle','slow','flux')}
  out[name]=o
 Path('summary.json').write_text(json.dumps(out,indent=1))
 return out
if __name__=='__main__':
 allsets={k:study(k) for k in sys.argv[1:] or keys}
 if not sys.argv[1:]:summary(allsets)
