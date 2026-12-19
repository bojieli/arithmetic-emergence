from pathlib import Path
import json
def read(k):return json.loads(Path(k+'.json').read_text())
spectra=read('spectra')
D={(x['d'],x['r'],x['beta'],x['phi'],x['static'],x['gamma']):x for x in spectra}
def row(d,r,b=1,f=.01,s=False,g=.001):return D[d,r,b,f,s,g]
def ratio(d,r,b=1,f=.01,s=False,g=.001,mode='0'):return row(d,r,b,f,s,g)['modes'][mode][2]
out=[]
for d in sorted({x['d']for x in spectra}):
 entry=dict(d=d)
 entry['charged_beta_effect']=max(abs(a[1]-b[1])for x in spectra if x['d']==d and x['r']>0 and x['beta']for a,b in zip(x['modes'].values(),row(d,x['r'],0,x['phi'],x['static'],x['gamma'])['modes'].values()))
 entry['max_speed_error']=max(abs(v[3]-x['pred_speed_ratio'])for x in spectra if x['d']==d for k,v in x['modes'].items()if v[3]!=None)
 entry['matched_max_beta0']=max(abs(ratio(d,0,0,f,s,mode='matched')-ratio(d,1,0,f,s,mode='matched'))for f in [.01,-.01]for s in [False,True])
 entry['pair']=[dict(r=r,beta=beta,rate=ratio(d,r,beta),odd=(ratio(d,r,beta)-ratio(d,r,beta,-.01))/2,even=(ratio(d,r,beta)+ratio(d,r,beta,-.01))/2-1,static=ratio(d,r,beta,s=True),no_edge=ratio(d,r,beta,g=0),speed=row(d,r,beta)['modes']['.05'][3])for r in [-1,2]for beta in [0,1]]
 entry['matched_raw']=[ratio(d,r,mode='matched')for r in [0,1,2]]
 entry['pred_speed_ratio']=row(d,0)['pred_speed_ratio']
 out.append(entry)
 print(d,entry['max_speed_error'],entry['matched_max_beta0'],entry['matched_raw'])
assert max(x['charged_beta_effect']for x in out)==0
Path('summary.json').write_text(json.dumps(out,indent=1))
