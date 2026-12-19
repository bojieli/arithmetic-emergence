from test import *
a=np.arange(257)/8
_,A,B=list(filters(a))[2]
Path('matrices.json').write_text(json.dumps(dict(A=A.tolist(),B=B.tolist())))
