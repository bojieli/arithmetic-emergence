from forecast import *
def trial(rows):
 pos=[q[1]/q[0] for q in rows]
 v=[q[2]/q[0] for q in rows[:-1]]
 x=[.5*(a+b) for a,b in zip(pos,pos[1:])]
 grad=statistics.mean(q[8]/q[0] for q in rows[:-2])
 # R150 uses legacy R131 normalization to compare with older records.
 gscale=-.001*.000782253198350689/(4*math.pi*.04*(25+.20890894205034952)*30**2)
 grad_ratio=.001*grad/gscale
 return dict(dv=v[-1]-v[0],dx=x[-1]-x[0],gradient_ratio=grad_ratio,gradient=grad,Q=rows[0][0],
   drift=max(abs(q[0]/rows[0][0]-1) for q in rows),continuity=max(abs((b-a)*5-t) for a,b,t in zip(pos,pos[1:],v)),
   cut=max(abs((q[2]-q[3])/q[0]) for q in rows),tail=max(abs(q[9]/q[0]) for q in rows))
keys=('dv','dx','gradient')
def read(idx,cfg):
 path=Path(f'packet{idx}.bin')
 z=list(struct.iter_unpack('<11d',path.read_bytes()))
 modes=[(d,m) for d in cfg['d'] for m in (1,0)]
 logs=path.with_suffix('.log').read_text().splitlines()
 measured=[(int(s.split()[1])//5,int(s.split()[2])) for s in logs if s.startswith('trial ')]
 assert len(z)==42*len(modes) and measured==modes
 return {str(d):[trial(z[42*(2*j+1):42*(2*j+2)]),trial(z[84*j:84*j+42])] for j,d in enumerate(cfg['d'])}
def main():
 z=calculate();assert z==json.loads(Path('frozen.json').read_text())
 gamma=[.128,.256,.512]
 rows=[];summary={};checks=z['checks']
 for j,g in enumerate(gamma):
  m=[]
  for i in range(8):
   c=z['cases'][i]
   if j==0:r=old['cases'][str(32+i)]
   else:r=read(8*(j-1)+i,cfg[i//2])
   for k in keys:
    h=1 if k=='gradient' else 2
    peak=g**h*max(abs(a[k][0]) for a in c.values())
    for d,a in c.items():
     target=r[d][1][k]-r[d][0][k]
     pred=a[k][0]*g**h;nextterm=a[k][1]*g**(h+2)
     entry=dict(case=i,gamma=g,key=k,d=int(d),target=target,eligible=abs(pred)>.01*peak)
     for name,value in [('leading',pred),('next',pred+nextterm)]:
      entry[name]=dict(value=value,residual=value-target,relative=abs((value-target)/value),scaled=abs((value-target)/peak),flip=target*value<0)
     m.append(entry)
  rows+=m
  summary[str(g)]={}
  for k in keys:
   w=[x for x in m if x['key']==k]
   def report(name):
    err=[r[name]['relative'] for r in w if r['eligible']]
    return dict(count=len(w),eligible=len(err),median=statistics.median(err),worst=max(err),fails=sum(y>=.005 for y in err),max_scaled=max(y[name]['scaled'] for y in w),scaled_fails=sum(y[name]['scaled']>=.005 for y in w),flips=sum(y[name]['flip'] for y in w))
   a=report('leading');b=report('next')
   summary[str(g)][k]=dict(leading=a,next=b,reduction=a['median']/b['median'])
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
