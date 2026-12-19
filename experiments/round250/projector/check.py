from pathlib import Path
import json,sys
def load(path):return json.loads(Path(path).read_text())
def test(where):
 direct=load(where/'direct.json');tangent=load(where/'tangent.json')
 assert len(direct)==len(tangent)==45
 assert max(abs(q['error']) for q in direct if q['law']=='split')<.001
 assert max(abs(q['error']) for q in tangent)<.001
 assert max(q['relative_full'] for q in direct)<.001
 for name,q in load(where/'binding.json').items():
  assert len(q)==18
  assert all(r['accepted']==(r['law']=='split') for r in q)
  assert max(r['move']['peak'] for r in q)<.1
  print(name,max(abs(r['rate']-1) for r in q if r['law']=='split' and r['d']>=32))
 print('finite differences outside .1%',[(q['d'],q['law'],q['r'],q['error']) for q in direct if abs(q['error'])>.001])
test(Path(sys.argv[1] if len(sys.argv)>1 else '.'))
