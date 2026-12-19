from run import *
from statistics import median
def read_mask(axis):
 rows=[]
 with Path(f'{axis}-300.bin').open('rb') as stream:
  while header:=stream.readline():
   h=list(map(float,header.split()))
   blank,a,b,t=map(int,h[2:6]);buf=stream.read(51*51*16)
   x,w=h[8:10];cx=iround(x);cw=iround(w)
   values={k:[0j,0.,0] for k in ('inner','outer','sparse','site','full')}
   for i,(re,im) in enumerate(struct.iter_unpack('<dd',buf)):
    ix=i%51-25;iw=i//51-25
    R=math.hypot(ix+cx-x,iw+cw-w)
    if R>25:continue
    z=complex(re,im)
    for k,valid in [('inner',R<=12.5),('outer',R>12.5),('sparse',ix%5==iw%5==0),('site',ix==iw==0),('full',True)]:
     if valid:
      values[k][0]+=z*z;values[k][1]+=abs(z)**2;values[k][2]+=1
   assert abs(values['full'][1]-h[15])<1e-9
   for key,(q,e,n) in values.items():
    rows.append(dict(axis=axis,blank=blank,a=a,b=b,t=t,mask=key,correct=decode(q)==a*b%5,share=e/h[15],n=n))
 assert len(rows)==2250
 out=[]
 for k in values:
  for bl in (0,1):
   subset=[r for r in rows if r['blank']==bl and r['mask']==k]
   out.append(dict(axis=axis,mask=k,blank=bl,correct=sum(x['correct'] for x in subset),share=median(x['share'] for x in subset),n=median(x['n'] for x in subset)))
 print(axis,[(x['mask'],x['correct'],round(x['share'],4),x['n']) for x in out if not x['blank']])
 return dict(summary=out,rows=rows)
if __name__=='__main__':
 z=[read_mask(d) for d in range(3) if Path(f'{d}-300.bin').exists()]
 if len(z)==3:Path('aperture.json').write_text(json.dumps(z,indent=1)+'\n')
