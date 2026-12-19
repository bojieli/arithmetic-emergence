from design import layouts
from verify import prove
from dual_certificate import matrix,Path,json
weights=json.loads(Path('selected.json').read_text())
out={}
for d in (1,2,3):
 q=matrix(d)
 out[d]={}
 for tag,c,M in layouts(d,q):
  z=prove(M,weights[str(d)][tag],c)
  out[d][tag]=z
  print(d,tag,z,flush=True)
Path('proof.json').write_text(json.dumps(out,indent=1))
