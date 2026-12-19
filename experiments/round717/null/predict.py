from pathlib import Path
s=Path('../../round707/bracket/discrete.py').read_text()
insert="""
 e=np.sum(C,axis=0)/5
 assert abs(e@e-1)<1e-12
 proj=np.eye(k)-np.outer(e,e)
 H[:,sl(0),:]=proj@H[:,sl(0),:]
 H[:,:,sl(0)]=H[:,:,sl(0)]@proj
 H[:,sl(0),sl(0)]+=np.outer(e,e)
"""
s=s.replace("exec(s)","s=s.replace(' print(job',"+repr(insert)+"+' print(job')\nexec(s)")
s=s.replace("for tag in 'abcd' for dt in [.025,.05]","for tag in 'dc' for dt in [.05]")
s=s.replace("print('PRED',family","print('BAL',family,m,z.real,g,abs(z.real/g-1),F[N],F[N-1],flush=True)\n  print('PRED',family")
exec(s)
