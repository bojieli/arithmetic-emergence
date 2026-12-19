from analyze import *
for key in sys.argv[1:]:
 p=Path(key+'.part')
 if not p.exists():p=p.with_suffix('.bin')
 n=p.stat().st_size//(301*490*8)
 with p.open('rb') as f:
  for i,(wid,m,_,_) in enumerate(rows(key)[::2]):
   if 2*i+2>n:break
   v=array('d');v.fromfile(f,301*490*2)
   if sys.byteorder!='little':v.byteswap()
   u={}
   for j in range(490):
    z,a,b=zs[j//70],(j//35)%2,bs[j%35]
    u[z,a,b]=[(v[490*k+j]-v[490*(301+k)+j])/(.0004*e[k%4]) for k in range(301)]
   if m==0:free=u;continue
   def dt(z,a,b):return timing(u[z,a,b],free[z,a,b],z+20)['fit']
   for a in (0,1):
    for b in targets:
     vals=[dt(20,a,b),c*(dt(20,a,b+2)-dt(20,a,b-2))/4,(dt(22,a,b)-dt(18,a,b))/4,flux(u,a,b)-flux(free,a,b)]
     print(key,wid,m,a,b,*[round(x*1e6,6) for x in vals])
