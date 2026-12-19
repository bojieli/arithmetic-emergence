from pathlib import Path
s=Path('path.py').read_text()
i=s.index(' v=[')
j=s.index('with tempfile')
u=s[i:j].replace('zip(xs,xs[1:])','zip(xx,xx[1:])').replace('(.2*c','(.2*k*c').replace(' tau=[0]',' if max(map(abs,v))>=1:return [min(v),max(v),sum(abs(y)>=1 for y in v)]\n tau=[0]').replace('+.2*math','+.2*k*math').replace('zip(vals,tau)','zip(vals[::k],tau)').replace('return [d,g,a,min(v),max(v),tau[-1],out,tau]','return [min(v),max(v),0,tau[-1],out,tau]')
s=s[:i]+' def segment(k):\n  xx=xs[::k]\n'+''.join(' '+line for line in u.splitlines(True))+' return [d,g,a,xs,[segment(k)for k in [1,5,10,20,40]]]\n'+s[j:s.index('for r in res:')]
exec(s)
for r in res:
 print(r[:3],*[('invalid',t[2],round(t[1],4))if t[2]else tuple(round(100*max(a[i]for a in t[4]),4)for i in [0,1])for t in r[4]])
Path('path.json').write_text(json.dumps(res))
