from config import *
for d in (1,2,4,8,16):
 o=json.loads(Path(str(d)+'.json').read_text())
 print(d,'err',o['error'],'imaginary',o['imaginary'])
 for i,g in enumerate(o['profiles']):
  print(d,i,'origin',*(round(q['origin']*1.e6,5) for q in g.values()))
  print(d,i,'worst',min((q['unknown']*1.e6,key) for key,q in g.items()))
