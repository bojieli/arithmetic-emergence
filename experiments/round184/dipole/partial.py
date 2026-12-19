from analyze import *
for key in sys.argv[1:]:
 f=Path(key+'.part')
 if not f.exists():f=f.with_suffix('.bin')
 v=array('d');v.frombytes(f.read_bytes())
 if sys.byteorder!='little':v.byteswap()
 n=params(key)[0]
 for i,(_,m,s,_) in enumerate(rows(key)):
  if i>=len(v)//(301*12):break
  for j,r in enumerate(radii):
   if r not in (8,16):continue
   trace=[(v[12*(301*i+k)+j]-v[12*(301*i+k)+j+6])/(.0004*disk(n,r)*e[k%4]) for k in range(301)]
   ref=template(n,'sync')
   print(key,m,s,r,'peak',max(map(abs,trace)),'fit',timing(trace,ref,40)['fit']*1e6 if s==1 and max(trace)>.5*peak(ref,40)[1] else '-')
