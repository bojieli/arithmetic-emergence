from analyze import *
dirs=[]
for key in tasks():
 for opts in cases(*key):
  dirs.append(path(*key,*opts))
assert all(f.exists() for f in dirs)
rr=list(csv.DictReader(open('rates.csv')))
pp=list(csv.DictReader(open('pairs.csv')))
print(len(dirs),len(rr),len(pp))
assert len(dirs)==len(rr)==2*len(pp)
for k in ['stepmin','stepmax','minamp','local','drift']:
 z=[float(x[k]) for x in rr];print(k,min(z),max(z))
def get(rr,h=.125,a=1,k=0,l=0,d=12,r=8,b=1,w=12,c=1):
 return next(z for z in rr if (float(z['h']),float(z['A']),int(z.get('K',0)),int(z['linear']),int(z['jet']),int(z['div']),int(z['edge']),int(z['W']),int(z['corr']))==(h,a,k,l,d,r,b,w,c))
for k in [0,1,2]:
 q=rr if k else pp
 val=lambda **kw:float(get(q,k=k,**kw)['peak'])
 print(k,'edge/step/site/site 4A sensitivity ppm',val()-val(b=0),val()-val(r=16),val()-val(d=24),val(a=4)-val(d=24,a=4))
 if k:print(k,'linear site minus R1206 phase',get(q,k=k,l=1)['shift'])
u=[]
for j,a,K,W,l,d in tasks():
 if l or d!=12 or K!=1:continue
 for c in (0,1):
  x,y=[read(j,a,k,W,0,12,c,8,1)[0] for k in (1,2)]
  def errors(z):return (z[J]-z[I])/(tau[J]-tau[I])*1e6
  f,h,p=[np.abs(errors(z))>500 for z in [x,y,y-x]]
  blocks=[]
  for k in [1,2]:
   def raw(m,c):
    q=previous(j,a,m,1,8,k,c,W)
    return phase(q)
   blocks.append(PchipInterpolator(raw(0,0),t)(raw(1,2))-tau)
  u.append(dict(h=2.**-j,A=a,W=W,corr=c,any_bad=sum(f|h|p),pair_only=sum(p&~f&~h),prev_pair=stats(blocks[1]-blocks[0])['peak']))
save('checks',u)
