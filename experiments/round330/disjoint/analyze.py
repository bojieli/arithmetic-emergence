from launch import *
import math,statistics,struct
def rms(a):return math.sqrt(statistics.mean(x*x for x in a))
def read(i):
 c=design['cases'][i];p=design['params']
 z=list(struct.iter_unpack('<12d',Path(f'coefficient{i}.bin').read_bytes()))
 assert len(z)==2*(8*c['L']*c['sub']+1)
 scale=.032**2*p['rho']*p['W']*c['L']/c['Q']
 out={}
 for j,d in enumerate(c['goals']):
  channels={}
  for k in range(12):
   a=k//6;b=k%6//3;l=k%3
   key='IS'[b]+'IS'[a]
   channels.setdefault(key,[]).append(scale*c['reception'][a][l]*math.fsum(t[k] for t in z[j::2]))
  out[d]=dict(channels=channels,full=sum(map(sum,channels.values())),blend=sum(channels['II']))
 return out
def stats(v):
 a=list(map(abs,v));return dict(n=len(a),rms=rms(a),maximum=max(a),minimum=min(a)) if a else dict(n=0)
def diagnostic(ch):
 def val(m):
  a,b,c,d=[math.fsum(ch[key][l] for l in m) for key in ('II','IS','SI','SS')]
  return a*d/b/c-1
 d=val((0,1,2));n=val((0,))
 return dict(D=d,D0=n,effect=d-n)
def main():
 p=design['params'];c=design['cases']
 raw={i:read(i) for i in range(len(c)) if Path(f'coefficient{i}.bin').exists()}
 prior=json.loads(Path('paired.json').read_text())
 idx={(x['family'],x['j'],x['L'],x['d']):x for x in prior['rows'] if x['D']==2 and x['t']==32}
 rows=[];err=[]
 for i,data in raw.items():
  x=c[i];f=x['family'];L=x['L'];j=x['j']
  E=x['A']**2*x['mass']*.5*(x['w']**2/p['alpha']+x['m1']+p['W']*x['gradient'])
  err.append(abs(E/x['energy']-1))
  for d,r in data.items():
   g=x['goals'][d];U=g['value'];S=g['scalar'];ch=r['channels']
   old=((18,28) if f else (24,30))[int(d)==60]
   b=idx[f,j,L,old];near=diagnostic(prior['raw'][str(b['i'])][str(old)]['channels'])
   far=diagnostic(ch)
   ratio=lambda k:abs(far[k]/near[k])
   rows.append(dict(i=i,family=f,j=j,L=L,d=int(d),old=old,reference=abs(U/x['static'][d]),near=near,far=far,
     full=r['full']/U,blend=r['blend']/U/S,zero_full=sum(v[0] for v in ch.values())/U,zero_blend=ch['II'][0]/U/S,
     ratio_D=ratio('D'),ratio_effect=ratio('effect')))
 checks=dict(complete=len(raw),missing=[i for i in range(len(c)) if i not in raw],energy=max(err),quadrature=design['quadrature'],
             weakest=min(r['reference'] for r in rows),flips={k:sum(r[k]<0 for r in rows) for k in ('full','blend')})
 summary={}
 for L in [8,16,32]:
  w=[x for x in rows if x['L']==L]
  if not w:continue
  s={z:stats(x[z]-1 for x in w) for z in ('full','blend','zero_full','zero_blend')}
  for k in ('D','D0','effect'):
   s[k]={t:stats(x[t][k] for x in w) for t in ('far','near')}
   s[k]['ratio']=s[k]['far']['rms']/s[k]['near']['rms']
  s['pair']=stats(x['ratio_effect'] for x in w)
  s['flags']=sum(x['ratio_effect']>=.1 for x in w)
  summary[L]=s
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows,raw=raw),indent=2)+'\n')
if __name__=='__main__':main()
