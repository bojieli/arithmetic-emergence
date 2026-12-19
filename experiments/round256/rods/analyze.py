from launch import *
def score(w,tol):
 v=list(map(abs,w));return dict(n=len(v),maximum=max(v),fails=sum(y>=tol for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text())
 lines=Path('observations.txt').read_text().splitlines();assert len(lines)==len(jobs())
 direct=[]
 for args,line in zip(jobs(),lines):
  r,m,law,amp=args[:4];a,b=[math.acos(float(t)/2) for t in line.split()]
  z=next(y for y in x['check'] if y['r']==r and y['m']==m and y['law']==law)
  got=-math.log(b/a)/(2*.032*amp)
  direct.append(dict(r=r,m=m,law=law,amp=amp,measured=got,forecast=z['slope'],error=got-z['slope']))
 checks=dict(direct=score((a['error'] for a in direct),.00002))
 rows=[];summary={}
 for z in x['rows']:
  if z['n']!=128:continue
  for clock in (1,2):
   a,b,c=[t for t in z['obs'] if t['clock']==clock]
   for j in range(2):
    v=a['slopes'][j]
    rows.append(dict(clock=clock,r=z['r'],m=z['m'],label=z['label'],law=z['law'],kind=['length','speed'][j],measured=v,error=v-z['forecast'][j],smooth_error=v-limit(0.,z['r'],z['law'])[j],bias=v-b['slopes'][j],mesh=v-c['slopes'][j]))
 for k in ('bias','mesh'):checks[k]=score((r[k] for r in rows),.001)
 for label in ('smooth','fixed'):
  for kind in ('length','speed'):
   sub=[r for r in rows if r['label']==label and r['kind']==kind]
   summary[label+'_'+kind]=score((r['error'] for r in sub),.002)
   if label=='fixed':summary['smooth_on_fixed_'+kind]=score((r['smooth_error'] for r in sub),.002)
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,direct=direct),indent=2)+'\n')
if __name__=='__main__':main()
