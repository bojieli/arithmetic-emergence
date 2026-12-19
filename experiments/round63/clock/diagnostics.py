from score import *
def rms(x):return math.sqrt(statistics.fmean(v*v for v in x))
def diagnostic(p):
 ctr,pilot,data=raw(p)
 ref=[complex(*z) for z in p['curves']['projected']]
 labels=[cmath.exp(1j*k*math.pi/4) for k in range(8)]
 yy=[signal(data[8,k],6) for k in range(8)]
 u=signal(pilot[-601:],6)
 late=[]
 for j in range(480,601):
  z=[y[j]/abs(y[j])/s for s,y in zip(labels,yy)]
  m=sum(z)/8
  assert abs(m)>1e-10
  known=all(abs(y[j])>=.0002 for y in yy)
  rel=[cmath.phase(v/m) for v in z]
  assisted=[cmath.phase(v/z[0]) for v in z]
  late.append(dict(j=j,known=known,length=abs(m),reference=cmath.phase(m/ref[j]),pilot=cmath.phase(m/u[j]),residual=max(map(abs,rel)),zero=max(map(abs,assisted))))
 q=dict(min_length=min(r['length'] for r in late),reference_rms=rms([r['reference'] for r in late]),pilot_rms=rms([r['pilot'] for r in late]),max_distortion=max(r['residual'] for r in late),
        max_zero_error=max(r['zero'] for r in late),distorted=sum(r['residual']>=math.pi/8 for r in late),zero_errors=sum(r['zero']>=math.pi/8 for r in late),invalid=sum(not r['known'] for r in late))
 return dict(s=p['s'],d=p['d'],age=p['age'],summary=q,late=late)
def main():
 verify('common')
 cases=[diagnostic(p) for p in json.loads(Path('predictions.json').read_text()) if Path("late%d_%d_%d.txt"%(p['s'],p['d'],p['age'])).exists()]
 name='diagnostics.json' if len(cases)==18 else 'partial_diags.json'
 Path(name).write_text(json.dumps(cases,indent=2,allow_nan=False)+'\n')
 if cases:
  for label in cases[0]['summary']:
   vs=[p['summary'][label] for p in cases]
   print(label,min(vs),max(vs),sum(vs))
if __name__=='__main__':main()
