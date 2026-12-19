from orient import *
if sys.argv[1]=='curl':
 import curl
 curl.install()
dirs.append((mul((11,10,2),1/15),mul((-10,10,5),1/15),mul((2,-5,14),1/15)))
for i,(d,a,b) in enumerate(dirs):
 assert max(abs(length(v)-1) for v in (d,a,b))<1e-14 and length(plus(d,cross(a,b),-1))<1e-14
 for n in (8,16,32,64,128):
  z,s,t,gap,pos=measure(n,i,12,20)
  print(i,n,abs(z/predict(0.)-1),abs(s),abs(t),s.real,s.imag,gap,pos,flush=True)
  if sys.argv[1]=='curl':
   curl.improved.cache_clear();curl.improvement.cache_clear()
