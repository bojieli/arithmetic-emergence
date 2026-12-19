from forecast import *
verify('protocol');verify('frozen')
stored=json.loads(Path('frozen.json').read_text())
for n in [512,1024]:
 test=forecast('early',n)
 largest=0.
 for x,y in zip(stored,test):
  assert x['cfg']==y['cfg']
  for key,values in x['predictions'].items():
   for a,b in zip(values,y['predictions'][key]):
    largest=max(largest,abs(fit(a)/fit(b)-1))
 print(n,largest,flush=True)
