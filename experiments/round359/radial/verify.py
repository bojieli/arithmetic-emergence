from score import *
for key,coarse,fine in [('refine2','sync2_1','fine2_1'),('refine4','sync4_78','fine4_78'),('refine5','stable5','fine5')]:
 if not Path(key+'.gz').exists():continue
 vals=[]
 for k in (coarse,fine,key):
  args,t=load(k)
  v=[x[3] for x in t[:401]]
  vals.append(v)
  print(k,'m50 1600-3200',min(v[200:]),max(v[200:]),'m2h',max(x[5]for x in t[:401]),'drift',max(abs(x[7]+x[8]-t[0][7])for x in t[:401]))
 for x,y in zip(vals,vals[1:]):print('max error through 3200',max(abs(a-b)for a,b in zip(x,y)))
print('step discrepancy on h=.25',diff('fine5','finehalf5'))
o=json.loads(Path('results.json').read_text())
print('action drift',max(v['action'] for v in o.values()))
for k in ['sync2_1','sync3_1','sync4_1','sync5_1','sync2_78','sync4_78','stable5','longsync2_1','longsync2_78','longsync3_1','longsync4_78','long5','long32d4','long32d5']:
 v=o[k]
 print(k,'initial, peak 25, peak 50, late 25, late 50',v['energy'],v['peak25'],v['peak50'],v.get('12800',v['6400'])[:2])
