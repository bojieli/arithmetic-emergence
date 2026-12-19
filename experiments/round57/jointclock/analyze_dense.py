from run import *
def load_dense(d):
 records={r:[[] for j in range(4)] for r in (4,6,8)}
 age=283 if d==-2 else 300
 for line in Path(f'dense/axis{d}.txt').read_text().splitlines():
  vals=list(map(float,line.split()))
  R,i,v,l,t=vals[:5]
  assert len(vals)==13 and all(map(math.isfinite,vals))
  group=records[int(R)][int(l)]
  assert abs(t-.2*(len(group)-(age if l<2 else 0)))<1e-6
  group.append(vals[5:])
 assert all(list(map(len,v))==[601+age,601+age,601,601] for v in records.values())
 if age==300:
  raw=read(d)
  assert all(a==b[::2] for a,b in zip(raw,records[4]))
 return records
def summary(moving,stationary,d,r,t0):
 v=2*speed(moving[0][100:301])
 p=math.sqrt(1-v*v/1.01)
 gt=300 if t0==-1 else 283
 timing=round(60*p,8)
 out=dict(axis=d,radius=r,rest_epoch=.2*gt,p=p,write_age=timing)
 m=signal(moving[1][300:],6)
 ref1=signal(stationary[1],6)
 ref2=signal(stationary[2],6)
 refs={'moving':m,'stationary_pilot':[interpolate(ref1,(i+300)*p) for i in range(601)],'stationary_write':[interpolate(ref2,i*p) for i in range(601)]}
 for source in ['stationary_pilot','stationary_write']:
  refs[source+'_offset']=[z*cmath.exp(1j*cmath.phase(m[0]/refs[source][0])) for z in refs[source]]
 codes=[]
 for i in (2,3):
  a=signal(moving[i],6)
  b=signal(stationary[i],6)
  q=diag(moving[i],stationary[i],6,p,.0002)
  carrier=diag(moving[i],stationary[i],4,p,.2)
  for info in [q,carrier]:info['rate']*=2;info['rest']*=2
  replay=[interpolate(b,j*p) for j in range(601)]
  def anchor(z):
   u=angles(z)
   return [j-u[0] for j in u]
  s1,s2=anchor(a),anchor(replay)
  row=dict(source=i,tag=q,carrier=carrier,minimum_moving=min(map(abs,a)),minimum_rest=min(map(abs,b)),written_replay_rate=fit(s1)/fit(s2)-1,
           pilot_rate=fit(s1)/fit(angles(m))-1,proper_rms=math.sqrt(statistics.fmean((x-y)**2 for x,y in zip(s1,s2))),
           windows=[fit(s1[t:])/fit(s2[t:])-1 for t in [0,300,480]])
  codes.append(row)
 out['rates']=codes
 out['signs']={}
 for name,z in refs.items():
  threshold=.0002 if name.startswith('stationary_write') else .0004
  trials=[]
  for h in [2,3]:
   tag=signal(moving[h],6)
   trials.append([abs(u)>=.0002 and abs(v)>=threshold and (-1)**h*(u*v.conjugate()).real>0 for u,v in zip(tag,z)])
  ok=[a and b for a,b in zip(*trials)]
  out['signs'][name]=dict(fraction=sum(ok)/601,late=sum(ok[480:])/121,sparse=[ok[j] for j in [480,540,600]])
 return out
def main():
 verify('dense/protocol')
 q={j:load_dense(j) for j in [-2,-1,0,1,2]}
 out=[summary(q[d][r],q[t][r],d,r,t) for t in [-1,-2] for d in range(3) for r in (4,6,8)]
 Path('dense/results.json').write_text(json.dumps(out,indent=2)+'\n')
 for row in out:
  x=row['rates'][0]
  print(row['axis'],row['radius'],round(row['rest_epoch'],2),*[round(n,6) for n in [x['carrier']['error'],x['tag']['error'],x['written_replay_rate'],x['minimum_moving'],x['minimum_rest'],x['tag']['peak']]],*[sum(s['sparse']) for s in row['signs'].values()])
if __name__=='__main__':main()
