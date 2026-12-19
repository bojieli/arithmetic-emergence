from pathlib import Path
import json,struct,math,statistics
def prediction(rows):
 q,w,x,y,j,k,g=zip(*rows)
 dv=[(b-a*i/z)/z for a,b,i,z in zip(j,k,w,q)]
 dx=[(b-a*i/z)/z for a,b,i,z in zip(x,y,w,q)]
 return dict(dv=dv[-2]-dv[0],dx=.5*(dx[-1]+dx[-2]-dx[1]-dx[0]),
  gradient=statistics.mean(a/b for a,b in zip(g[:-2],q[:-2])),
  drift=max(abs(a/q[0]-1) for a in q),leak=max(abs(a/q[0]) for a in w),
  continuity=max(abs(5*(b-a)-c) for a,b,c in zip(dx,dx[1:],dv)),Q=q[0]/4)
def predictions():
 cfg=json.loads(Path('predictions.json').read_text())
 output={}
 for i in range(2*len(cfg)):
  path=Path(f'forecast{i}.bin')
  d=cfg[i//2].get('d',[-36,-30,-24,24,30,36])
  rows=list(struct.iter_unpack('<7d',path.read_bytes()))
  assert len(rows)==42*len(d)
  output[str(i)]={str(x):prediction(rows[j*42:(j+1)*42]) for j,x in enumerate(d)}
 return output
if __name__=='__main__':
 Path('absolute.json').write_text(json.dumps(predictions(),indent=2)+'\n')
