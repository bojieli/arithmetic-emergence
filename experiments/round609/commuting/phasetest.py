from pathlib import Path
src=Path('locking.py').read_text().replace("print('phase',label","return Qp,e,kraw,kcorr\n print('phase',label").split("for label in ['mixed','weak']")[0]
src=src.replace("exec(s+","exec(s.replace(' print(label,q,N',' if False:print(label,q,N')+")
exec(src)
for label in ['mixed','weak']:
 for L in [400,600,1000]:
  for N in [4,5]:
   _,_,r0,k0=calculate(label,0,N,L)
   for q in [1,2]:
    Qp,e,raw,k=calculate(label,q,N,L)
    print(label,L,N,q,'kappa',e,raw-r0,k-k0,'growth',np.sqrt(complex(-(k-k0)/Qp)))
