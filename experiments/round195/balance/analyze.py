from launch import *
def main():
 coeff=json.loads(Path('coefficients.json').read_text())
 rows=[]
 for idx,(i,gamma,nphase,harm) in enumerate(families):
  logs=Path(f'packet{idx}.log').read_text().splitlines()
  assert [s for s in logs if s.startswith('trial ')]==[f'trial {d*5} nphase {nphase} harm {harm} gamma {gamma:.12g}' for d in distances]
  raw=list(struct.iter_unpack('<12d',Path(f'packet{idx}.bin').read_bytes()))
  assert len(raw)==len(distances)
  for j,(x,d) in enumerate(zip(raw,distances)):
   q=x[1];delta=[t/q for t in x[8:12]]
   y=dict(idx=idx,d=d,gamma=gamma,initial=list(x[:4]),final=list(x[4:8]),change=delta,
     residual=sum(delta),initial_leak=max(abs(t/q) for t in x[2:4]),
     crosscheck=max(abs(delta[k]-(x[k+4]-x[k])/q) for k in range(4)))
   if d in (20,32):
    pred=coeff[i][2 if d==20 else 3]['charge']*gamma**2
    y['predicted']=pred;y['error']=abs(delta[1]/pred-1)
   if gamma==.032 and abs(delta[1])>1e-9:
    y['pair_error']=abs(delta[0]/delta[1]+1)
   if gamma==.128:
    baseline=rows[(idx%2)*4+j]['change']
    y['scale']=[abs(delta[k]/baseline[k]/256-1) for k in (2,3) if abs(baseline[k])>1e-15]
   rows.append(y)
 checks={k:max(abs(y[k]) for y in rows) for k in ('initial_leak','residual','crosscheck')}
 w=[y['pair_error'] for y in rows if 'pair_error' in y]
 u=[z for y in rows if 'scale' in y for z in y['scale']]
 summary=dict(paired=len(w),pair_fail=sum(e>=.01 for e in w),pair_max=max(w,default=None),scales=len(u),scale_fail=sum(e>=.02 for e in u),scale_max=max(u,default=None))
 for g in (.032,.128,.256,.512):
  z=[r['error'] for r in rows if r['gamma']==g and 'error' in r]
  summary[str(g)]=dict(maximum=max(z),above_1pct=sum(x>=.01 for x in z))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
