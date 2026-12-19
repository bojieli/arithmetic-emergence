from score import *
for p in sorted(Path('.').glob('*.gz')):
 if p.stem.startswith('F'):continue
 args,rows=load(p.stem);print(p.stem)
 for t,u in [(400,2200),(1800,3600),(1000,4000)]:
  c=[r[-2]for r in rows[t//2:u//2+1]]
  w=peak(c,.033);A=abs(spec(c,w))
  out=[r[3+9+7]for r in rows[(t+200)//2:(u+200)//2+1]]
  b=[abs(spec(out,w*i))for i in [1,2,3]]
  print(t,u,*['%.6g'%x for x in (w,A,*b,b[1]/A**2)])
