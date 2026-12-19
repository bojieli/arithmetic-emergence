from pathlib import Path
import json
def load(name):return json.loads(Path(name).read_text())
def key(r,side):return {1:'coarse',2:'middle',3:'fine'}[r]+('104' if side==104 else '')
def main():
 ref=load('prediction.json')
 observed={}
 for side in (120,104):
  for d in ([1,2] if side==120 else [1,2,3]):
   f=Path(key(d,side)+'.json')
   if f.exists():observed[d,side]=load(f)['primary']
 results={}
 for side in (120,104):
  if (1,side) not in observed:continue
  for start,end in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]:
   if (end,side) not in observed or (start and (start,side) not in observed):continue
   rows={}
   for tag,coarse in observed[1,side].items():
    b=tag.split('/')[1]
    record={}
    for q,eq in [('delay','delay'),('angle','theta'),('slow','slow')]:
     if b=='0' and q=='angle':continue
     def theory(d,h):return ref[f'r{d}-{h}']['fields'][b]['base'][eq] if d else 0.
     def value(d):return observed[d,side][tag][q] if d else 0.
     y=value(end)-value(start)
     p=theory(end,'.1')-theory(start,'.1')
     pc=theory(end,'.2')-theory(start,'.2')
     record[q]=dict(predicted=p,measured=y,error=abs(y-p),relative=abs((y-p)/y) if y else None,
       coarse_normalized=abs((y-p)/coarse[q]),sign_match=y*p>0,mesh_error=abs(pc-p))
    rows[tag]=record
   results[f'{side}/{start}/{end}']=rows
   picks=[value['delay' if tag.endswith('/0') else 'angle'] for tag,value in rows.items()]
   print(side,start,end,max(v['relative'] for v in picks),sum(v['sign_match'] and v['relative']<.30 for v in picks),len(picks))
 Path('comparison.json').write_text(json.dumps(results,indent=1))
if __name__=='__main__':main()
