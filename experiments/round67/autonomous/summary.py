from run import *
panels=json.loads(Path('results.json').read_text())['panels']
scores=[]
lines=['# Trigger and replacement counts','','Each pair of speed and controller has four nonzero old products, two replacement families, and four observation times. The primary column is b′=−1 at +42. The old-only and solitary controls each have 16 late readings. Pre counts old answers before attempting replacement. The joint score drops cases with overlapping spatial controls. Blank is the matched replacement experiment on an empty background.','','| Speed | Rule | Pre /4 | Primary /4 | Both targets /32 | With controls /32 | Joint | Old only /16 | Solitary /16 | Blank /32 | Missing /32 |','|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|']
for panel in panels:
 s=panel['summary']
 def total(modes,kind='correct',blank=0,t=None):
  return sum(x[kind] for x in s if x['mode'] in modes and x['blank']==blank and (x['t']==t if t else x['t']>212))
 repl=(0,1)
 y=dict(speed=panel['speed']/100,rule=panel['rule'],pre=total([2],t=212),primary=total([0],t=424),direct=total(repl),control=total(repl,'controlled'),joint=f"{total(repl,'joint')}/{total(repl,'eligible')}",old=total([2]),solitary=total([3]),blank=total(repl,blank=1),missing=total(repl,'missing'))
 lines.append('| '+' | '.join(map(str,y.values()))+' |')
 if panel['events']:
  no=[x for x in panel['events'] if x['mode']==4]
  assert len(no)==10 and all(sum(x['events'])==0 for x in no)
  y['silent_missing']=sum(x['missing'] for x in s if x['mode']==4)
  y['silent_trials']=sum(x['n'] for x in s if x['mode']==4)
  y['silent_triggers']=sum(sum(x['events']) for x in no)
  y['premature']=sum(x['premature'] for x in panel['events'])
 scores.append(y)
 print(y)

lines.extend(['','The off comparator comes from R64 after replication of the .35 primary records. For the off control a trigger count does not apply. See trigger_check.json for event counts and summary.json for silent-control checks.'])
Path('counts.md').write_text('\n'.join(lines)+'\n')
pixel_error=max(abs(x-y) for (h,p),(j,q) in zip(read('1-35.bin'),read('3-35.bin')) for x,y in zip(p,q))
assert pixel_error<1e-12
Path('summary.json').write_text(json.dumps(dict(scores=scores,BC_pixel_max=pixel_error),indent=1)+'\n')
