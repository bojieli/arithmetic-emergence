import numpy as np
from unittest.mock import patch
import runpy,io,contextlib
def fake(key):
 sign={'plus':1,'minus':-1,'rest':0}[key.split('_')[0]]
 t=np.arange(721)
 a=np.zeros((721,2,3,10))
 v=sign*.008
 ph=t*np.sqrt(1-v*v)*.38
 a[:,:,:,6]=ph[:,None,None]
 a[:,:,:,3]=(.712768189823743*((v+.0001)*t+.01*np.cos(2*ph)))[:,None,None]
 return a
s=io.StringIO()
with patch.object(np,'loadtxt',fake),contextlib.redirect_stdout(s):runpy.run_path('score.py')
print(s.getvalue())
assert s.getvalue().count('True True True')==9
assert s.getvalue().count('relative spread 0.0 True')==3
