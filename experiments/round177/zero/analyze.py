from locate import *
def trial(rows):
 pos=[q[1]/q[0] for q in rows]
 v=[q[2]/q[0] for q in rows[:-1]]
 x=[.5*(a+b) for a,b in zip(pos,pos[1:])]
 grad=statistics.mean(q[8]/q[0] for q in rows[:-2])
 # R150 uses legacy R131 normalization to compare with older records.
 gscale=-.001*.000782253198350689/(4*math.pi*.04*(25+.20890894205034952)*30**2)
 grad_ratio=.001*grad/gscale
 return dict(dv=v[-1]-v[0],dx=x[-1]-x[0],gradient_ratio=grad_ratio,gradient=grad,Q=rows[0][0],
   drift=max(abs(q[0]/rows[0][0]-1) for q in rows),continuity=max(abs((b-a)*5-t) for a,b,t in zip(pos,pos[1:],v)),
   cut=max(abs((q[2]-q[3])/q[0]) for q in rows),tail=max(abs(q[9]/q[0]) for q in rows))
def measure(i,design):
 modes=[(d,m) for d in design['selected'] for m in (1,0)]
 lines=Path(f'packet{i}.log').read_text().splitlines()
 labels=[(int(s.split()[1]),int(s.split()[2])) for s in lines if s.startswith('trial ')]
 assert modes==labels
 raw=list(struct.iter_unpack('<11d',Path(f'packet{i}.bin').read_bytes()))
 assert len(raw)==42*len(modes)
 ims=[trial(raw[j*42:j*42+42]) for j in range(len(modes))]
 obs={d:{k:ims[2*j][k]-ims[2*j+1][k] for k in ('dv','gradient','dx')} for j,d in enumerate(design['selected'])}
 checks={k:max(z[k] for z in ims) for k in ('drift','continuity')}
 mid=design['midpoint'];pred=design['forecast'];roots=design['roots']
 scores={}
 for k in ('dv','gradient'):
  anchor=max(abs(pred[mid+s][k]) for s in (-40,40))
  errors={x:abs(obs[x][k]-pred[x][k])/anchor for x in obs}
  measured=crossing({x:obs[x] for x in design['bracket'].get(k,[])},4,k,mid/40)
  error=abs(measured['root']-roots[k]) if measured else None
  scores[k]=dict(anchor=anchor,measured=measured,location_error=error,success=error is not None and error<.01,errors=errors,max_error=max(errors.values()))
 diff=roots['dv']-roots['gradient'] if len(design['bracket'])==2 else None
 carrier=roots['dv']-roots['carrier'] if roots['carrier'] and roots['dv'] else None
 flip=obs[mid]['dv']*obs[mid]['gradient']<0
 same=all(obs[mid][k]*pred[mid][k]>0 for k in ('dv','gradient'))
 return dict(case=i,design=design,checks=checks,observations=obs,records=ims,scores=scores,offset=diff,endpoint_shift=carrier,opposite=flip,matching=same)
if __name__=='__main__':
 design=[solve(i,False) for i in range(4)]
 assert json.loads(json.dumps(design))==json.loads(Path('frozen.json').read_text())
 cases=[measure(i,z) for i,z in enumerate(design)]
 checks={k:max(z['checks'][k] for z in cases) for k in ('drift','continuity')}
 summary=dict(root_count=sum(y['success'] for z in cases for y in z['scores'].values()),eligible=sum(z['offset'] is not None and abs(z['offset'])>=.05 for z in cases),opposite=sum(z['opposite'] and z['matching'] and z['offset'] is not None and abs(z['offset'])>=.05 for z in cases),max_scaled=max(s['max_error'] for z in cases for s in z['scores'].values()))
 for z in cases:print(z['case'],z['offset'],z['endpoint_shift'],z['opposite'],z['matching'],[s['location_error'] for s in z['scores'].values()])
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,cases=cases),indent=2)+'\n')
