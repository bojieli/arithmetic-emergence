import json
from pathlib import Path
rows=[x for x in json.loads(Path('results.json').read_text())['rows'] if x['mode']==0 and x['v']==.35]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="550" viewBox="0 0 1120 550"><rect width="1120" height="550" fill="#f3f7fa" rx="20"/>']
def text(x,y,t,size=23,c='#15384a',anchor='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial" text-anchor="{anchor}" font-size="{size}">{t}</text>')
text(40,54,'Energy and the computed signal can travel differently',36)
text(40,96,'Minimum fraction within five units of the moving center, for a = 2 and b = 1',25)
for i,title in enumerate(['Original impulses','Inputs shaped like the carrier']):
 x=307+411*i
 text(x,159,title,26)
 d=next(x for x in rows if x['a']==2 and x['kind']==i)
 for j,(field,name,c) in enumerate([('mass','Total energy','#0b766b'),('variance','Counter variation','#377596'),('harmonic','Product signal','#b95525')]):
  y=201+j*75
  if not i:text(40,y+22,name,26)
  val=d[field]
  for w,color in [(295,'#dce5eb'),(val*295,c)]:
   s.append(f'<rect x="{x}" y="{y-5}" width="{w}" height="35" rx="5" fill="{color}"/>')
  text(x+303,y+22,f'{100*val:.1f}%',24)
text(40,455,'Each bar uses its own total over the full field. Samples span indices 240–300.',23)
text(40,496,'The shaped inputs also produced a strong response without the moving carrier.',23)
Path('transport.svg').write_text(''.join(s)+'</svg>')
