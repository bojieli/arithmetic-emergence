from pathlib import Path
import json
files=list(Path('results/1692').glob('*/*.out'))
assert len({f.stem for f in files})==len(files)==8
for m in ['baseline','144','300','cap']:
 for site in ['core','sensor']:
  g=[x for f in files for x in json.loads((Path('../../round1753/duration')/f if m=='baseline' else f).read_text()) if x['site']==site and x.get('model','baseline')==m]
  assert len(g)==40
  print(m,site,all(x['valid'] and x['forward'] for x in g),max(x['peak'] for x in g),*[max(max(x['rates'][k]) for x in g) for k in [2,3,4]])
