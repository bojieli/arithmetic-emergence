"""Projection margins for the supplementary neutral-only phase reference."""
from replay_phase import *
def main():
 z,w=trajectory()
 rows=[]
 for s in speeds:
  for d in range(3):
   hist=Path(f'late{s}_{d}.txt')
   if not hist.exists():continue
   q=load(hist)
   prefix=[list(map(float,line.split()))[1:] for line in Path(f'early{s}_{d}.txt').read_text().splitlines()]
   v=velocity(prefix[100:])
   scale=predict(w,v,d,False)/w
   ref=[interp(z,(300+j)*scale) for j in range(601)]
   for R,arms in q.items():
    for j in [2,3]:
     obs=signal(arms[j],6);best=[]
     for i in range(480,601):
      a=obs[i];b=ref[i]
      margin=(-1)**j*(a*b.conjugate()).real/abs(b)
      best.append((margin,margin/abs(a),abs(a),abs(b)))
     rows.append(dict(speed=s,axis=d,R=R,arm=j,minimum_projection=min(x[0] for x in best),minimum_cosine=min(x[1] for x in best),minimum_magnitude=min(x[2] for x in best),minimum_template=min(x[3] for x in best)))
 name='margin_results.json' if len(rows)==120 else 'margin_partial.json'
 Path(name).write_text(json.dumps(rows,indent=2)+'\n')
 for R in radii:
  x=[z for z in rows if z['R']==R]
  print(R,len(x),*[min(r[j] for r in x) for j in ['minimum_projection','minimum_cosine','minimum_magnitude','minimum_template']])
if __name__=='__main__':main()
