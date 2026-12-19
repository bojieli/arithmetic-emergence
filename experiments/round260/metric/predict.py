import math,json,statistics
from pathlib import Path
def read(name):return json.loads(Path(name+'.json').read_text())
def rms(v):return math.sqrt(statistics.mean(x*x for x in v))
def sinc(x):return math.sin(x)/x if x else 1.
def predict():
 vals=read('rods');d=read('design');p=d['params']
 C=p['beta']/p['alpha'];c=math.sqrt(p['alpha']*p['W'])
 coeff=[];rows=[];moving=[]
 for law in (0,1):
  ct=next(r['measured'] for r in vals['direct'] if r['r']==1 and r['m']==0 and r['law']==law and r['amp']==.0005)
  cx=next(r['measured'] for r in vals['rows'] if r['r']==0 and r['m']==20 and r['law']==law and r['clock']==1 and r['kind']=='length')
  coeff.append([ct,cx]);L=dict(measured=cx,swapped=ct-cx,lapse=0.,conformal=ct)
  def F(s,x):return ct-x*s*s
  for family,key in [('phase','data'),('fixed','fixed')]:
   for r in read('phase')[key]:
    if r['ref']!=256 or key=='data' and r['m']!=1024:continue
    s=c*r['p']/math.sqrt((c*r['p'])**2+p['alpha']*p.get('mu'+str(r['r']),0.))
    rows.append(dict(family=family,law=law,r=r['r'],s=s,T=r['T'],m=r['m'],obs=r['H'][law],pred={k:F(s,x) for k,x in L.items()}))
  for z in read('transverse')['rows']:
   if z['n']==256 and z['L']==2560:
    s=z['fraction']
    rows.append(dict(family='transverse',law=law,r=z['r'],s=s,obs=z['avg'][law],pred={k:F(s,x)/C for k,x in L.items()}))
  for z in read('longitudinal')['rows']:
   if z['n']==128 and z['L']==10240 and z['law']==law:
    s=z['s'];X=c*2*math.pi/40
    G=.5*(sinc((1-s)*X)+sinc((1+s)*X));J=.5*(sinc((1-s)*X)-sinc((1+s)*X))
    rows.append(dict(family='longitudinal',law=law,r=z['r'],s=s,obs=z['smoothed'][0],pred={k:((ct-x)*((1-2*s*s)*G+s*J)+x*(1-s*s)*(G-s*J))/C for k,x in L.items()}))
  for i,z in enumerate(d['cases']):
   if (z['L'],z['D'],z['sub'])!=(8,4,8):continue
   s=z['source']/c;u=z['probe']/c
   for offset,t in z['goals'].items():
    moving.append(dict(family='reserved' if z['family'] else 'primary',law=law,i=i,d=int(offset),s=s,u=u,ideal=t['scalar'] if law else 1.,pred={k:F(s,x)*F(u,x)/(C*C) for k,x in L.items()}))
 return dict(coeff=coeff,rows=rows,moving=moving,maxchange=max(abs(r['ideal']-r['pred']['measured']) for r in moving))
if __name__=='__main__':
 x=predict();print(x['coeff'],x['maxchange'])
 Path('predictions.json').write_text(json.dumps(x,indent=2)+'\n')
