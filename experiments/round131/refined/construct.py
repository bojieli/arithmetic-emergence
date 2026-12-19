from pathlib import Path
s=Path('../../round126/lower/forecast.py').read_text().replace('from math import','import json\nfrom math import')
s=s.replace('J0(a):','J0(a,ref):').replace('design(1,False)','mode(1,False,ref)').replace('24**3','12**3*ref**2')
s=s.replace('upper,blend,count','upper,blend,ref,count').replace('design(2,upper)','mode(2,upper,ref)')
s=s.replace(' vacuum=', ' k=K/ref**2\n c2=.04*(25*(1+K-k)+k)\n vacuum=').replace('.04*(25+K)','(c2/ref**2)')
s=s.replace('9.6*K-.6*design(2,False)','9.6*k-.6*mode(2,False,ref)').replace('2*.04*K*','2*.04*k/ref**2*')
s=s.replace('41','(40*ref+1)').replace('q/norm','q/norm*ref').replace('position=.2*','position=.2/ref*').replace('((c2/ref**2)*8)','(c2*8)')
s=s[:s.index("if __name__")]
s+="""
if __name__=='__main__':
 results={}
 prev=json.loads(Path('../../round126/lower/forecast.json').read_text())
 for ref in (1,2):
  print('J0',ref,J0(.05,ref))
  for high in (False,True):
   for blend in (False,True):
    key=('blend' if blend else 'full')+('upper' if high else 'lower')
    r=predict(high,blend,ref)
    assert abs(r['velocity']/predict(high,blend,ref,100)['velocity']-1)<1e-10
    if ref==1:assert abs(prev[key]['velocity']/r['velocity']-1)<1e-12
    results[key+str(ref)]=r
    print(key,ref,r['velocity'],r['point_ratio'],r['mu0'])
 Path('forecast.json').write_text(json.dumps(results,indent=1))
"""
Path('forecast.py').write_text(s)
