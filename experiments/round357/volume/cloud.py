from pathlib import Path
p=Path('../../round250/stress/eig.py')
s=p.read_text()
p.write_text(s[:s.index('lib=ct.')]+'''def solve(a,n,vectors=False):
 import numpy as np
 h=np.frombuffer(a,np.complex128).reshape((n,n),order='F')
 w,v=np.linalg.eigh(h,UPLO='U')
 return w.tolist(),v.T.tolist() if vectors else None
'''+s[s.index('def put'):])
