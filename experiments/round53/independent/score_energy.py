from run import *
def compare():
 verify('model512');verify('model1024');verify('mechanism')
 base=[x for x in score('energy') if x['end']-x['start']==240]
 f,g=(json.loads(Path(f'model{n}.json').read_text()) for n in (512,1024))
 out=[]
 for row,coarse,fine in zip(base,f,g):
  assert list(row['cfg'])==fine['cfg']==coarse['cfg']
  row['rho']=fine['rho']
  for x,p,q in zip(row['clocks'],fine['pred'],coarse['pred']):
   x.update(new=p,new_err=x['observed']/p-1,step_err=p/q-1,ok=abs(x['observed']/p-1)<.001 and abs(x['observed']-p)<abs(x['observed']-x['coordinate']))
  row['new_passes']=not row['failures'] and all(x['ok'] for x in row['clocks'])
  out.append(row)
 assert len(out)==36
 usable=[r for r in out if not r['failures']]
 print('trials usable passes before after',len(out),len(usable),sum(x['passes'] for x in out),sum(x['new_passes'] for x in out))
 for j in range(2):
  z=[r['clocks'][j] for r in usable]
  print(j,sum(abs(x['err']) for x in z)/len(z),sum(abs(x['new_err']) for x in z)/len(z),max(abs(x['step_err']) for x in z),sum(abs(x['new_err'])<abs(x['err']) for x in z))
 for r in out:
  if r['cfg'][:2]==[5,16]:print(r['cfg'][5],r['diagnostics']['speed'],r['failures'],r['rho'],[x['new_err'] for x in r['clocks']],r['new_passes'])
 Path('energy_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':compare()
