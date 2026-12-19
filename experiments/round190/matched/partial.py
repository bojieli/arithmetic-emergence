from config import *
from array import array
v=array('d')
src=Path('matched.part')
v.frombytes((src if src.exists() else src.with_suffix('.bin')).read_bytes())
if sys.byteorder!='little':v.byteswap()
i=0
for label,row in trials('matched')[1::2]:
 i+=2*43*12
 if i>len(v):break
 a=v[i-24:i]
 start,end=a[2]/a[0],a[14]/a[12]
 if row[1]==0:free=(start,end);continue
 print(label,row[1],round((start-free[0])*1e12,4),round((end-free[1])*1e7,4))
