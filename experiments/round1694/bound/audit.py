import json
from pathlib import Path
for f in sorted(Path('results').glob('*/*/*.out')):
 for r in json.loads(f.read_text()):
  if r['lag']!=1200 or r['mode']!=0:continue
  ppm,a,b,i,s,e,x,y=r['smooth']
  assert abs(s)<=x+1e-9 and abs(e)<=y+1e-9
  assert abs(ppm-(e-s-.02*(x+y))*1e6/1200)<1e-6
  print(f.stem,r['site'],r['avg'],12612+i/2,12612+i/2+600,a,b,round(s,6),round(e,6),round(ppm,3),round((e-s-.6)/(x+y),6))
