from acquire import *
with tempfile.TemporaryDirectory() as t:
 exe=build(t)
 def slices(a,b,ca,pil,amp):
  x=array('d',subprocess.check_output([exe,*map(str,(8,1,a,b,1,1,.001,40,ca,amp,pil,0,0,0,1))]))
  assert len(x)==400000
  return x
 for amp in (.25,1.5):
  A=[slices(a,-1,0,0,amp) for a in range(5)]
  B=[slices(-1,b,0,0,amp) for b in range(5)]
  for pil in (0,1e-5):
   C=slices(-1,-1,.15,pil,amp)
   def support(x):return {i//125 for i,v in enumerate(x) if v}
   sa=set.union(*map(support,A));sb=set.union(*map(support,B));sc=support(C)
   print(len(sa&sb),len(sa&sc),len(sb&sc),sorted(sa&sc));assert not (sa&sb or {i for i in (sa|sb)&sc if i<1600})
   err=0
   for a in range(5):
    for b in range(5):
     D=slices(a,b,.15,pil,amp)
     err=max(err,max(abs(i+j+k-l) for i,j,k,l in zip(A[a],B[b],C,D)))
   print(amp,pil,len(sa),len(sb),len(sc),err)
   assert err<1e-18
