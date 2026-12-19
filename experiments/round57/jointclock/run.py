from foundation import *
import cmath,statistics,model
def read(d):
 a=[[] for i in range(4)]
 for line in Path(f'axis{d}.txt').read_text().splitlines():
  vals=list(map(float,line.split()))
  assert len(vals)==12 and all(map(math.isfinite,vals))
  i,v,l,t=vals[:4]
  assert i==max(0,d) and v==(0 if d<0 else .35)
  z=a[int(l)]
  assert abs(.4*len(z)-(60 if l<2 else 0)-t)<1e-6
  z.append(vals[4:])
 assert list(map(len,a))==[451,451,301,301]
 return a
def position(rows,j):
 return list(accumulate([math.remainder(y[j]-x[j],100) for x,y in zip(rows,rows[1:])],initial=rows[0][j]))
def speed(rows):
 return math.hypot(*(fit(position(rows,j)) for j in (0,1)))
def signal(rows,j):
 return [complex(*v[j:j+2]) for v in rows]
def angles(z):
 raw=list(map(cmath.phase,z))
 return [x+raw[0] for x in phase(raw)]
def diag(x,y,j,p,threshold):
 a,b=signal(x,j),signal(y,j)
 m,n=angles(a),angles(b)
 obs,rest=fit(m),fit(n)
 peak=max(abs(y-x) for z in [m,n] for x,y in zip(z,z[1:]))
 low=min(abs(c) for c in a+b)
 err=obs/rest/p-1
 usable=peak<=.9*math.pi and low>=threshold
 return dict(rate=obs,rest=rest,ratio=obs/rest,error=err,min_abs=low,peak=peak,usable=usable,passes=usable and abs(err)<.001 and abs(obs-p*rest)<abs(obs-rest))
def interpolate(z,j):
 i=max(1,min(len(z)-3,int(j)));f=j-i
 return sum(z[i+t]*math.prod((f-u)/(t-u) for u in range(-1,3) if u!=t) for t in range(-1,3))
def signs(x,y,p):
 written=[signal(x[j],6) for j in [2,3]]
 moving=signal(x[1][150:],6)
 pilot=signal(y[1],6);rest=signal(y[2],6)
 ref={'moving':moving,'stationary_pilot':[interpolate(pilot,p*(150+i)) for i in range(301)],
      'stationary_write':[interpolate(rest,p*i) for i in range(301)]}
 for name in ['stationary_pilot','stationary_write']:
  shift=cmath.phase(moving[0]/ref[name][0])
  ref[name+'_offset']=[z*cmath.exp(1j*shift) for z in ref[name]]
 out={}
 for name,z in ref.items():
  target=.0002 if name.startswith('stationary_write') else .0004
  normalized=[[(-1)**j*(a*b.conjugate()).real/(abs(a)*abs(b)) for j,a in enumerate(w)] for w,b in zip(zip(*written),z)]
  ok=[min(row)>0 and abs(z[i])>=target and min(abs(u[i]) for u in written)>=.0002 for i,row in enumerate(normalized)]
  out[name]=dict(fraction=sum(ok)/301,late=[ok[j] for j in [240,270,300]],min_projection=[min(normalized[j]) for j in [240,270,300]],
                 min_reference=min(map(abs,z)),first_loss=next((.4*j for j,v in enumerate(ok) if not v),None))
 return out
def energy(rows):
 a,b,u,v=rows
 e0=[z[2] for z in a[150::5]]
 ratios=[]
 for arm in [u,v]:
  r=[z[2]/e-1 for z,e in zip(arm[::5],e0)]
  ratios.append(dict(at_write=r[0],mean=statistics.fmean(r),largest=max(map(abs,r)),last=r[-1],energy=statistics.fmean(z[2] for z in arm[::5])))
 return dict(neutral=statistics.fmean(e0),range=max(e0)/min(e0)-1,arms=ratios)
def analyze(x,y):
 v=speed(x[0][50:151]);p=math.sqrt(1-v*v/1.01)
 out=dict(speed=v,p=p,late_speed=speed(x[0][150:]),energy=energy(x),signs=signs(x,y,p))
 pre={};post=[]
 for j in [0,1]:
  pre[j]=[diag(x[j][:151],y[j][:151],4,p,.2)]
  if j:pre[j].append(diag(x[j][:151],y[j][:151],6,p,.0004))
 for start,end in [(0,120),(0,60),(60,120),(96,120)]:
  for j in range(4):
   lo=round(start/.4)+(150 if j<2 else 0)
   hi=lo+round((end-start)/.4)+1
   pair=[diag(x[j][lo:hi],y[j][lo:hi],4,p,.2)]
   if j:pair.append(diag(x[j][lo:hi],y[j][lo:hi],6,p,.0004 if j==1 else .0002))
   post.append(dict(start=start,end=end,source=j,clocks=pair,passes=all(q['passes'] for q in pair)))
 out.update(pre=pre,post=post)
 return out
def compare(data,file):
 err=[]
 for line in Path(file).read_text().splitlines():
  vals=list(map(float,line.split()))
  i=round(vals[8]/.4);x=data[int(vals[0])]
  ref=vals[9:]
  curr=[position(x[0],j)[i+150] for j in (0,1)]+x[1][i+150][6:8]+x[2][i][6:8]+x[3][i][6:8]
  err.extend(abs(a-b) for a,b in zip(ref,curr))
 assert max(err)<1e-9
 return max(err)
def main():
 verify('protocol')
 y=read(-1)
 data=[read(d) for d in range(3)]
 res=[analyze(x,y) for x in data]
 rest=energy(y)
 ratios=[1.]
 for q in res:
  ratios.append(q['energy']['neutral']*q['p']/rest['neutral'])
  ratios.extend(a['energy']*q['p']/b['energy'] for a,b in zip(q['energy']['arms'],rest['arms']))
 mods=model.predict(ratios)
 for i,q in enumerate(res):
  q['surrogates']=mods[1+3*i:4+3*i]
  print(i,q['speed'],q['p'],q['late_speed'],q['surrogates'][0])
  print('pre',[x['error'] for group in q['pre'].values() for x in group])
  for x in q['post'][:4]:
   print(x['source'],x['passes'],[(round(s['error'],7),round(s['min_abs'],7),round(s['peak'],4)) for s in x['clocks']])
  print([(k,v['late'],round(v['fraction'],4)) for k,v in q['signs'].items()])
 out=dict(rest=rest,runs=res,verification=compare(data,'reference.txt'))
 Path('results.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
