from pathlib import Path
def read(f):return [list(map(float,l.split()))for l in Path(f).read_text().splitlines()]
obs={(r,m,j):v[::2] for (r,m,j,h,*_),v in zip(read('input.txt')[1:],read('observations.txt'),strict=True)if h==.001}
errors=[]
for (r,m,frac,*_),values in zip(read('mixed.in')[1:],read('mixed.txt'),strict=True):
 a=frac/1000
 expected=[a*h+(1-a)*b for h,b in zip(obs[r,m,0],obs[r,m,1])]
 e=max(abs(x-y)for x,y in zip(values[::2],expected))
 print(int(r),int(m),a,e)
 errors.append(e)
print('peak',max(errors))
assert len(errors)==12 and max(errors)<5e-6
for b in (.2,.35,.5,.68,.8,.9,.95,.99):
 t=b*b/(1-b*b)
 cap=(1.01**.25-1)/t
 l,u=0.,1.
 for _ in range(80):
  a=(l+u)/2
  if (1+a*t)**4-1 <1-a:l=a
  else:u=a
 print('v, cap for 1%, minimax full fraction, minimax error',b,cap,a,1-a)
