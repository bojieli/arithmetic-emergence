from fractions import Fraction as F
import json
from pathlib import Path
def weights(a,b):return [(2*a+b)/4,(5*a+2*b)/3,(10*a+3*b)/4,(2*a+b)/2]
rows={}
for name,a,b,target in [('full',2,2,F(91,27)),('laplacian',F(3,2),3,3),('edges',0,6,2),('mixed',F(-37,2),43,F(91,27))]:
    w,x,y,z=weights(F(a),F(b))
    ratio=x*y/(2*z*w)
    assert ratio==target and w==F(3,2) and z==3
    fourth=[z,x*y/2+z*w,x*y*w/6+z*w*w/3]
    rows[name]=dict(w=list(map(str,[w,x,y,z])),ratio=str(ratio),third=str(x/weights(F(2),F(2))[1]),fourth=list(map(str,fourth)))
assert rows['full']['fourth']==rows['mixed']['fourth'] and rows['mixed']['third']=='-13/28'
rows['original_claim']='-13/56'
Path('exact.json').write_text(json.dumps(rows,indent=2)+'\n')
