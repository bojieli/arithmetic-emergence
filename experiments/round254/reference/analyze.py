from launch import *
def score(w,tol):
 v=list(map(abs,w));return dict(n=len(v),maximum=max(v),fails=sum(y>=tol for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text())
 v=[r for r in x['rows'] if r['n']==128 and r['L']==10240]
 lines=Path('observations.txt').read_text().splitlines();assert len(lines)==len(jobs())
 direct=[];rates=[]
 for args,line in zip(jobs(),lines):
  r,m,law,amp=args[:4];values=list(map(float,line.split()))
  z=next(y for y in x['check'] if y['r']==r and y['m']==m)
  d=[]
  for j,w in enumerate(z['samples']):
   pred=complex(*w['response'][law]);obs=complex(*values[2*j:2*j+2])
   direct.append(abs(obs-pred)/max(1.,abs(pred)))
   d.append(((obs-pred)/complex(*w['carrier'])).imag)
  rates.extend([(d[j+1]-d[j])/(2*z['theta']) for j in (0,2)])
 checks=dict(direct=score(direct,1e-5),rates=score(rates,1e-5))
 for k in ('raw','smooth'):checks[k]=score((a-b for z in v for a,b in zip(z[k],z['forecast'])),.001)
 y=json.loads(Path('transport.json').read_text())
 rows=[];comp=[];split=[]
 X=c*2*pi/40
 for z in y['rows']:
  if z['n']!=128 or z['L']!=10240:continue
  law=z['law'];s=z['s'];P=z['smoothed'][0]
  G=.5*(sinc((1-s)*X)+sinc((1+s)*X))
  J=.5*(sinc((1-s)*X)-sinc((1+s)*X))
  a={}
  for w in v:
   expected=z['forecast'][0]+w['B'][law]*(s*s*G-s*J)
   got=P+z['speed']*sin(z['speed']*2*pi/40)*w['smooth'][law]/(beta*W*2*pi/40)
   a[w['label']]=got
   rows.append(dict(r=z['r'],law=law,s=s,label=w['label'],measured=got,forecast=expected,error=got-expected))
  comp.extend([a['slow']-a['fast'],a['rest1']-a['rest2']])
  if not law:comp.extend([a[i]-a[j] for i in ['slow','fast'] for j in ['rest1','rest2']])
  if law and s>=.8:split.extend([a[j]-a[i] for i in ['slow','fast'] for j in ['rest1','rest2']])
 summary=dict(within=score(comp,.001),split=dict(n=len(split),minimum=min(split),fails=sum(y<=.6 for y in split)))
 for label in ('smooth','fixed'):
  summary[label]=score((r['error'] for r in rows if r['label'].isnumeric()==(label=='fixed')),.002)
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
