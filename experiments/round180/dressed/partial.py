from config import *
from array import array
for key in sys.argv[1:]:
 a=array('d');f=Path(key+'.bin')
 a.frombytes((f if f.exists() else f.with_suffix('.part')).read_bytes())
 if sys.byteorder!='little':a.byteswap()
 base=json.loads(Path('../../round150/universality/spectral/spectral.json').read_text())
 i=0
 for name,row in trials(key)[1::2]:
  i+=2*43*12
  if i>len(a):break
  z=a[i-24:i]
  dv=z[14]/z[12]-z[2]/z[0]
  if row[1]==0:free=dv
  elif row[1]==1:print(key,name,round((dv-free)*1e7,5),end=' ')
  elif row[1]==4:print('uniform',round((dv-free)*1e7,5))
