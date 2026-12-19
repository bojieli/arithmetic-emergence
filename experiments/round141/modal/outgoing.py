from analyze import *
for mode in ('iso','swap'):
 for k in (range(13)if mode=='iso'else range(1,6)):
  p=Path(f'{mode}{k:02d}.gz')
  assert p.exists()
  key,r=json.loads(gzip.decompress(p.read_bytes()))
  assert r[:341]==D[k][:341] and tuple(key)==jobs[k]
  a,b,g,*_=key
  w=a*b%5 if a*b>=0 and g and a>=0 else 5
  if mode=='iso': assert not any(x[i]for x in r[341:]for i in range(14,40,5))
  for off in (10,25):
   single,one,triple=events(r,off)
   c=Counter(z for l in single[400:]for z in l)
   t=Counter(triple[400:])
   n=sum(k!=w and k!=5 for k in triple[343:])
   j=next((t for t in range(343,501)if triple[t]!=5),None)
   peak=max(min(abs(I(x,i))/x[i+2]for i in range(off,off+15,5))for x in r[400:])
   print(mode,k,off,w,j,n,round(peak*1e12,4),c,t,triple[-1])
