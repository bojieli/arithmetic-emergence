from pathlib import Path
import json
def load(key):return json.loads(Path(key+'.json').read_text())
S=load('scan');V=load('validate');T=load('tighten')
for key,s in S.items():
 assert abs(V[key]-s['peak'])<=s['spatial']+1.e-11
 assert max(s['fixed'],s['moving'],s['peak'])<s['upper']
 print(key,'fixed moving grid all upper',*(s[q] for q in ('fixed','moving','peak','upper')))
for tag,t in T.items():
 s=S[tag+'/8']
 assert all(s[k]<=t['bounds'][i] for k,i in [('fixed',0),('moving',1),('peak',3)])
 print(tag,'tight bounds',t['bounds'])
