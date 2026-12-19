from pathlib import Path
import json
for f in sorted(Path('results').glob('*/*/*.out')):
 d=json.loads(f.read_text())
 for site in ['core','sensor']:
  g=sorted((r for r in d if r['site']==site),key=lambda r:r['width'])
  assert [r['width'] for r in g]==[576,1152,2304,3456]
  for r in g:
   for k,n in enumerate([1767,1768] if r['width'] in [576,2304] else [1774,1775]):
    path=Path('../../round'+str(n))/('slow' if n<1770 else 'width')/'results'/f.parent.name/(f.name if k else f.name.replace('1.5_','1.25_',1))
    if path.exists():assert json.loads(path.read_text())['sha256']==r['sha'][k]
  a,b,c,e=[r['odd']['spread'] for r in g]
  valid=all(r['gate'] for r in g)
  print(f.stem,site,valid,valid and a>b>c>e and e<a/4,*[round(v,4) for v in [a,b,c,e]],*[round(r['even']['spread'],4) for r in g])
