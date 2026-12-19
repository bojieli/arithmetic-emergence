from launch import *
def errors(values,threshold):
 v=list(map(abs,values));return dict(count=len(v),worst=max(v),failed=sum(x>=threshold for x in v))
def main():
 x=json.loads(Path('predictions.json').read_text());data=x['data'];fast=x['fixed']
 y=json.loads(Path('predictions.json').read_text())
 rows=[]
 direct=Path('observations.txt').read_text().splitlines();assert len(direct)==len(jobs())
 for z,d in zip(jobs(),direct):
  r,m,law,amp=z[:4]
  w=list(map(float,d.split()))
  for j,T in enumerate((8,16)):
   pred=next(q for q in y['check'] if q['r']==r and q['m']==m and q['T']==T)
   v=complex(*pred['sideband'][law]);u=complex(*w[2*j:2*j+2])
   phi=(u/complex(*pred['carrier'])).imag
   rows.append(dict(r=r,m=m,law=law,amp=amp,T=T,pred=[v.real,v.imag],measured=[u.real,u.imag],phase=phi,pred_phase=pred['phase'][law],error=abs(v-u)/max(1,abs(v)),phase_error=abs(phi-pred['phase'][law])))
 checks=dict(nonlinear=errors([q['error'] for q in rows],1e-5),ratio=errors([q['ratio_error'] for q in data+fast],1e-9),neutral=errors([q['ratio']/q['neutral_ratio']-1 for q in data if q['r']==0 and q['m']<=32 and q['ref']>=16],.01))
 s=[q for q in data if q['ref']==256]
 h=[q for q in s if q['m']==1024]
 w=[q for q in fast if q['ref']==256]
 summary=dict(continuum=errors([z for q in s for z in q['error']],.005),highest=errors([q['H'][0]-beta/alpha for q in h]+[q['H'][1] for q in h],.005),fixed=errors([q['H'][0]-q['target'] for q in w]+[q['H'][1] for q in w],.005))
 gaps=[1-y['H'][0]/z['H'][0] for y in w for z in w if not y['r'] and z['r'] and y['chi']==z['chi'] and y['T']==z['T']]
 summary['neutral_gap']=dict(minimum=min(gaps),maximum=max(gaps),failed=sum(x<=.05 for x in gaps))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,high=h,fixed=w),indent=2)+'\n')
if __name__=='__main__':main()
