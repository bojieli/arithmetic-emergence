from theory import *
def score(w,tol):
 v=list(map(abs,w));return dict(n=len(v),maximum=max(v),fails=sum(y>=tol for y in v))
def main():
 x=json.loads(Path('predictions.json').read_text())
 y=json.loads(Path('observations.json').read_text())
 assert len(x['check'])==len(y)==12
 checks=dict(direct=score(((a-b)/128 for a,b in zip(x['check'],y)),1e-7))
 z=x['rows'];quality=[r['quality'] for r in z]
 checks['quality']=dict(n=len(z),minimum=min(quality),fails=sum(w<=.9 for w in quality))
 v=[r for r in z if r['n']==128 and r['L']==512 and r['T']==48 and r['d']==.0001]
 for k,t in [('L',1024),('T',24),('d',.00005)]:
  a=[r for r in z if r['n']==128 and all(r[j]==b for j,b in dict(dict(L=512,T=48,d=.0001),**{k:t}).items())]
  assert len(a)==len(v)==72
  assert all(all(r[j]==q[j] for j in ('law','r','sigma','p','local')) for r,q in zip(v,a))
  checks[k]=score((r['observed']-q['observed'] for r,q in zip(v,a)),.001)
 summary=dict(error=score((r['error'] for r in v),.002),matched=score((r['observed'] for r in v if r['local']),.003),null=score((r['observed'] for r in v if not r['local'] and not r['law']*r['r']),.003))
 a=[r['observed'] for r in v if not r['local'] and r['law']*r['r']]
 summary['nonzero']=dict(n=len(a),minimum=min(a),maximum=max(a),fails=sum(q<=.03 for q in a))
 print(checks,summary)
 Path('results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=v),indent=2)+'\n')
if __name__=='__main__':main()
