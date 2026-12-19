from run import *
def evaluate():
 verify('initial_plan');verify('initial_blind')
 pred={x['launch']:x for x in json.loads(Path('initial_blind.json').read_text())}
 out=[]
 labels=['primary','static','mass_only','slow_only','null']
 for row in score('initial'):
  if row['end']-row['start']!=240:continue
  m,s,d,L,T,v,e=row['cfg']
  p=pred[v]
  row['pred_speed']=p['beta']*math.sqrt(1+.01/s**2)
  row['speed_error']=row['diagnostics']['speed']-row['pred_speed']
  for j,x in enumerate(row['clocks']):
   x['candidate_errors']={key:x['observed']/p[key][j]-1 for key in labels}
   x['initial_match']=abs(x['candidate_errors']['primary'])<.001 and abs(x['observed']-p['primary'][j])<abs(x['observed']-x['coordinate'])
  row['initial_match']=not row['failures'] and all(x['initial_match'] for x in row['clocks'])
  out.append(row)
 assert len(out)==48
 good=[y for y in out if not y['failures']]
 print('trials usable pass',len(out),len(good),sum(q['initial_match'] for q in out))
 for key in labels:
  err=[[abs(x['candidate_errors'][key]) for x in row['clocks']] for row in good]
  print(key,'passes by threshold',sum(max(e)<.001 for e in err),'MAE max',[(sum(x)/len(x),max(x)) for x in zip(*err)])
 print('max speed error',max(abs(y['speed_error']) for y in good))
 for y in out:
  if y['cfg'][:2]==[5,16]:print(y['cfg'][5],y['diagnostics']['speed'],y['speed_error'],y['failures'],[x['candidate_errors']['primary'] for x in y['clocks']],y['initial_match'])
 Path('initial_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':evaluate()
