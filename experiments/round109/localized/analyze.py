"""Unforced R107 stationary-carrier test. All field profiles use the same detector."""
from cases import *
from array import array
from math import sqrt,isfinite
from statistics import fmean
from pathlib import Path
import json
R=206;C=11;stride=C+6*R
e2=fmean(x*x for x in e)
c2=.04*(25+K)
def fetch(key):
 n,s,T,r,amp,taper=cases[key]
 a=array('d')
 with open(key+'.bin','rb') as f:
  a.fromfile(f,stride*3*T)
  assert not f.read()
 if sys.byteorder!='little':a.byteswap()
 assert all(map(isfinite,a))
 return [[a[i*stride:(i+1)*stride] for i in range(m*T,m*T+T)] for m in range(3)]
def verify():
 data=fetch('reference')
 expected={}
 for line in Path('../../round107/source/raw.txt').read_text().splitlines()[1:]:
  a=list(map(float,line.split()))
  if a[0]==0:expected[a[1],int(a[2])]=a
 err=0
 for m,g in enumerate([-1.,0.,.001]):
  for k,a in enumerate(data[m]):
   ref=expected[g,k]
   pairs=[(a[6],ref[7]),(a[8],ref[9])]
   if m==0:pairs.append((a[2],ref[8]))
   else:pairs.extend([(a[5],ref[3]),(a[9],expected[g,k+1][3]),(a[7],ref[5]),(a[10],ref[6])])
   err=max(err,max(abs(x-y) for x,y in pairs))
 blank=fetch('blank')
 maximum=max(abs(x) for mode in blank for row in mode for x in row)
 print('CPU reference max absolute difference, blank max',err,maximum,flush=True)
 assert err<1e-8 and maximum==0
 out=dict(cpu_max_abs=err,blank_max=maximum)
 Path('check.json').write_text(json.dumps(out,indent=1))
def radial(mode,k,r,j):
 # Snapshot index t-1 is the field *after* t updates.
 i=C+j*R+5*r
 return sum(e[t%4]*mode[t-1][i] for t in range(k-7,k+1))/(8*e2)
def l2(x,y):
 return sqrt(sum((a-b)**2 for a,b in zip(x,y))/sum(b*b for b in y))
def relative(x,y):return sqrt(fmean((a/b-1)**2 for a,b in zip(x,y)))
def source(mode,t):
 return .001*.008/5*sum(e[k%4]*mode[k][1] for k in range(t))/sum(e[k%4]**2 for k in range(t))
def energy(mode,t):return .008/5*.5*fmean(row[2]+row[1]-fp(k)*row[0] for k,row in enumerate(mode[:t]))
def metrics(mode,t):
 radii=[sqrt(row[3]/row[0]) for row in mode[:t]]
 fractions=[row[4]/row[0] for row in mode[:t]]
 strength=source(mode,t)
 E=energy(mode,t)
 return dict(source=strength,energy=E,source_over_energy=strength/E,r0=radii[0],r_last=radii[-1],max_growth=max(radii)/radii[0]-1,
   min_inside=min(fractions),last_inside=fractions[-1],min_difference_energy=min(row[1] for row in mode[:t]))
def vector(rows,key,quantity):return [u[quantity][key] for u in rows]
def compare(rows):
 out={}
 for field in ('potential','inward'):
  def v(k):return vector(rows,k,field)
  out[field]=dict(paired=l2(v('paired'),v('retarded')),full=l2(v('full'),v('retarded')),
       uncoupled_fraction=sqrt(sum(x*x for x in v('uncoupled'))/sum(x*x for x in v('retarded'))),
       point=relative(v('paired'),v('point')),full_point=relative(v('full'),v('point')),
       min_ratio=min(a/b for a,b in zip(v('paired'),v('point'))),
       max_ratio=max(a/b for a,b in zip(v('paired'),v('point'))))
 return out
def profile(data,t,r,j,strength):
 p={};g={}
 for m,key in enumerate(('retarded','uncoupled','full')):
  p[key]=radial(data[m],t,r,j)
  g[key]=(radial(data[m],t,r-1,j)-radial(data[m],t,r+1,j))*.5
 for field,norm in ((p,r),(g,r*r-1)):
  field['paired']=field['full']-field['uncoupled']
  field['point']=strength/(4*pi*c2*norm)
 return dict(t=t,r=r,axis=['+x','-x','+y','-y','+W','-W'][j],potential=p,inward=g)
def study(key):
 n,s,T,harm,amp,_=cases[key]
 data=fetch(key)
 radii=[4,6,8] if s==2 else [24,28,32]
 times=[48] if s==2 else [240,280,320]
 snapshots={}
 profiles=[];primary=[]
 for t in range(8,T+1,8):
  m=[metrics(mode,t) for mode in data]
  rows=[profile(data,t,r,j,m[0]['source']) for r in (range(2,11,2) if s==2 else range(4,41,4)) for j in range(6)]
  measured=[row for row in rows if row['r'] in radii]
  snapshots[t]=dict(tangent=m[0],uncoupled=m[1],full=m[2])
  if t in times:
   primary.extend(measured)
   snapshots[t]['scores']=compare(measured)
  profiles.extend(rows)
 # Summed neutral response and projected force equation.
 norm=err=0
 for a,b,d in zip(*data):
  norm+=a[9]**2
  err+=(d[9]-b[9]-a[9])**2
 out=dict(name=key,n=n,width=s,amplitude=amp,harmonic=harm,uniform_error=sqrt(err/norm),scores=compare(primary),
   final=snapshots[T],snapshots=snapshots,profiles=profiles)
 Path(key+'.json').write_text(json.dumps(out,indent=1))
 print(key,'uniform',out['uniform_error'],'scores',out['scores'],'source',out['final']['full'],flush=True)
 for t in times:print(t,'point RMS',*[snapshots[t]['scores'][f]['point'] for f in ('potential','inward')],flush=True)
 return out
def pair(one,two,scale=1):
 x,y=[json.loads(Path(k+'.json').read_text()) for k in (one,two)]
 def rows(d):
  return [r for r in d['profiles'] if r['t'] in ([48] if d['width']==2 else [240,280,320]) and r['r'] in ([4,6,8] if d['width']==2 else [24,28,32])]
 out={'source_ratio_error':scale*x['final']['tangent']['source']/y['final']['tangent']['source']-1}
 for field in ('potential','inward'):
  for method in ('paired','full','retarded'):
   a=[scale*u for u in vector(rows(x),method,field)]
   b=vector(rows(y),method,field)
   out[field+'_'+method]=dict(relative_l2=l2(a,b),max_abs=max(abs(p-q) for p,q in zip(a,b)))
 print(one,two,out,flush=True)
 return out
def contrasts():
 out={'near':pair('near600','near700'),'wide':pair('wide700','wide800'),'scale':pair('half700','wide700',4)}
 Path('pairs.json').write_text(json.dumps(out,indent=1))
if __name__=='__main__':
 for k in sys.argv[1:] or ['check','near600','near700','wide700','wide800','second700','half700','pairs']:
  if k=='check':verify()
  elif k=='pairs':contrasts()
  else:study(k)
