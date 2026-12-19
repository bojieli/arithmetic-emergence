from cases import *
from array import array
from statistics import fmean
def read(key):
 a=array('d')
 with open(key+'.bin','rb') as f:
  a.fromfile(f,1247*8)
  assert not f.read()
 if sys.byteorder!='little':a.byteswap()
 rows=[a[1247*i:1247*i+3] for i in range(8)]
 return dict(E=.008/10*fmean(r[1]+r[2]-fp(i)*r[0] for i,r in enumerate(rows)),L=.008/10*fmean(r[1] for r in rows))
a,b=read('lowpilot'),read('highpilot')
out=dict(low=a,high=b,equalE=.075*sqrt(a['E']/b['E']),equalL=.075*sqrt(a['L']/b['L']))
print(out)
Path('matching.json').write_text(json.dumps(out,indent=1))
