from launch import *
def stats(a,t):
 w=list(map(abs,a));return dict(n=len(w),maximum=max(w),minimum=min(w),fails=sum(z>=t for z in w)) if w else dict(n=0)
def main():
 x=json.loads(Path('predictions.json').read_text())
 lines=Path('observations.txt').read_text().splitlines()
 assert len(lines)==len(jobs())==36
 direct=[]
 for args,line in zip(jobs(),lines):
  r,m,law,amp=args[:4];values=list(map(float,line.split()));assert len(values)==8
  for j,T in enumerate((8,16)):
   z=next(q for q in x['check'] if q['r']==r and q['m']==m and q['law']==law and q['T']==T)
   for i,p in enumerate(z['response']):
    a=complex(*p);b=complex(*values[4*j+2*i:4*j+2*i+2]);direct.append(abs(a-b)/max(1.,abs(a)))
 checks=dict(direct=stats(direct,.00002))
 summary={};rows=[]
 for n in (4,16,64,256,1024):
  a=[r for r in x['rows'] if r['n']==n]
  v=[r for r in a if r['law']==0 and r['r']==0];w=[r for r in a if r['law']==0 and r['r']!=0]
  def error(r,k):return abs(complex(*r['measured'])-complex(*r[k]))
  s=dict(predicted=stats([r['error'] for r in a],.01),neutral_min=stats([error(r,'minimal') for r in v],.01),charged_xi=stats([error(r,'xi1') for r in w if r['K']>.5],.01),small=stats([error(r,'xi1') for r in w if r['K']<=.5],.01),neutral_change=stats([r['shift'] for r in v],.01),charged_change=stats([r['shift'] for r in w],.01))
  limits=[]
  for r in x['limit']:
   if r['n']!=n:continue
   m=r['m'];meas=complex(*r['measured'])/(m*(m+1))-(1-r['law']);goal=(1-r['law'])/(m*(m+1))
   limits.append(dict(n=n,L=r['L'],T=r['T'],law=r['law'],goal=goal,excess=[meas.real,meas.imag],magnitude=abs(meas),error=abs(meas-goal)))
  rows+=limits;s['limit']=stats([z['error'] for z in limits],.0002);s['last']=stats([z['magnitude'] for z in limits if z['L']==1280],.0003);summary[str(n)]=s
 print(checks,summary['1024'])
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,limits=rows,direct=direct),indent=2)+'\n')
if __name__=='__main__':main()
