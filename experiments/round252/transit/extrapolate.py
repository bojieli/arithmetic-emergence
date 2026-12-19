from pathlib import Path
import json
pred=json.loads(Path('../continuum/prediction.json').read_text())['r0-.1']['fields']
rows=[json.loads(Path(k+'-comparison.json').read_text()) for k in ('coarse','middle','fine')]
for b in (0,8,16,24):
 q='angle' if b else 'delay'
 a,x,y=[r[f'0/{b}'][q]['observed'] for r in rows]
 ref=pred[str(b)]['base']['theta' if b else 'delay']
 root=(9*y-4*x)/5
 print(b,1.e6*root,1.e6*ref,root/ref-1,(a-x)/(x-y),y/ref-1)
