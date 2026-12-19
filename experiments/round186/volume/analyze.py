from detector import *
def main():
 cases={i:read(i) for i in range(8)}
 f=json.loads(Path('forecast.json').read_text())
 samples=[v[m] for y in cases.values() for v in y['dv'].values() for m in (0,1)]
 checks=dict(energy=max(abs(y['energy_error']) for y in cases.values()),bond=max(abs(y['quadratic_error']) for y in cases.values()),charge=max(v['drift'] for v in samples),continuity=max(v['continuity'] for v in samples))
 rows=[];ratios=[]
 def z(i,d):return cases[i]['dv'][d]['response']
 for i in range(8):
  for d,m in modes[::2]:
   v=z(i,d);a=f[i][str(d)];scale=f[i%2][str(d)]['large']
   rows.append(dict(case=i,d=d,obs=v,pred=a,relative=abs(a['large']/v-1),flip=v*a['large']<0,errors={k:abs((v-y)/scale) for k,y in a.items()}))
   if i>1 and i%2==0:
    full=z(i,d)/z(0,d);blend=z(i+1,d)/z(1,d);D=blend/full
    ratios.append(dict(case=i,d=d,speed=data[i//2]['fraction'],full=full,blend=blend,D=D,small=abs(full)<.05,errors={k:abs(D-data[i//2][k]) for k in ('constant','clock','bond')}))
 def score(w,epsilon):
  return {k:dict(count=len(w),passed=sum(x['errors'][k]<epsilon for x in w),maximum=max(x['errors'][k] for x in w),median=statistics.median(x['errors'][k] for x in w)) for k in w[0]['errors']}
 checks['restored']=sum(x['obs']>0 and x['pred']['small']<0 for x in rows if x['case']>=4 and x['d']==-30)
 checks['flips']=sum(x['flip'] for x in rows)
 summary=dict(absolute=score(rows,.005),ratios=score(ratios,.1),retained=score([x for x in ratios if not x['small']],.1))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(cases=cases,rows=rows,ratios=ratios,checks=checks,summary=summary),indent=2)+'\n')
if __name__=='__main__':main()
