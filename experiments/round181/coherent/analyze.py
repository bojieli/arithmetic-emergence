from launch import *
keys=('plus','minus','dv','dx')
def observation(r):
 return dict(plus=math.sqrt(r[1]/r[0]),minus=math.sqrt(r[2]/r[0]),null=math.sqrt(r[3]/r[0]),charge=r[5]/r[4]-1,dx=r[7]/r[5]-r[6]/r[4],dv=r[9]/r[5]-r[8]/r[4],freeQ=r[4])
def main():
 coeff=coefficients()
 assert coeff==json.loads(Path('coefficients.json').read_text())
 obs=[]
 for idx,(i,gamma,nphase,harm) in enumerate(families):
  logs=Path(f'packet{idx}.log').read_text().splitlines()
  assert [s for s in logs if s.startswith('trial ')]==[f'trial {d*5} nphase {nphase} harm {harm} gamma {gamma:.12g}' for d in distances]
  rows=list(struct.iter_unpack('<10d',Path(f'packet{idx}.bin').read_bytes()))
  assert len(rows)==4
  obs.append([observation(r) for r in rows])
 checks=dict(null=max(y['null'] for x in obs for y in x),zero=max(abs(y[k]) for x in obs[10:12] for y in x for k in keys+('charge',)),distinct=max(y['minus'] for x in obs[8:10] for y in x),distinct_lower=min(y['plus'] for x in obs[8:10] for y in x))
 cases=[];rows=[]
 for idx in range(8):
  i,gamma,_,_=families[idx]
  for j,d in enumerate(distances):
   x=obs[idx][j];p=coeff[i][j]
   y=dict(i=i,gamma=gamma,d=d,qshift=x['charge'],prediction=p['charge']*gamma**2,freeQ_error=x['freeQ']/p['freeQ']-1)
   if idx<4 and x['minus']>1e-10:y['scale_error']=abs(16*obs[4+idx][j]['minus']/x['minus']-1)
   for k in keys:
    value=x[k];pred=p[k]*gamma**2;copy=p['only_'+k]*gamma**2
    peak=max(abs(z[k]) for z in coeff[i])*gamma**2
    y[k]=dict(value=value,pred=pred,copy=copy,residual=value-pred,relative=abs(value/pred-1) if pred else None,scaled=abs((value-pred)/peak),copy_error=abs((value-copy)/peak))
    if idx in (2,3):y[k]['alias']=abs(obs[idx+10][j][k]-value)/peak
   rows.append(y)
 checks['amplitudes']=[max(y['minus'] for y in x) for x in obs[:4]]
 checks['scaled_cases']=sum('scale_error' in y for y in rows)
 checks['scaling']=max((y['scale_error'] for y in rows if 'scale_error' in y),default=None)
 checks['alias']=max(y[k]['alias'] for y in rows for k in keys if 'alias' in y[k])
 summary={}
 for g in (.032,.008):
  w=[z for z in rows if z['gamma']==g]
  summary[str(g)]={k:dict(count=len(w),max_scaled=max(y[k]['scaled'] for y in w),max_rel=max(y[k]['relative'] for y in w if y[k]['relative'] is not None),fails=sum(y[k]['scaled']>=.005 for y in w),copy_fails=sum(y[k]['copy_error']>=.005 for y in w),copy_worst=max(y[k]['copy_error'] for y in w)) for k in keys}
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,observations=obs),indent=2)+'\n')
if __name__=='__main__':main()
