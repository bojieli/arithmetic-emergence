from analyze import *
def finecheck():
 data={k:study(k) for k in ('coarse','medium','fine','finer')}
 d1=comparison(data,'fine','medium')
 d2=comparison(data,'finer','fine')
 out={}
 for b in target:
  row=data['finer']['fields'][b]
  order={}
  for q in ('delay','theta','slow','moment','gain'):
   if q not in d2[b]:continue
   order[q]=d1[b][q]/d2[b][q]
  out[b]=dict(fields=row,refinement=d2[b],ratio=order)
 print('maximum change',max(max(v.values()) for v in d2.values()))
 print('free',[(k,v['free']) for k,v in data.items()])
 Path('limit.json').write_text(json.dumps(dict(targets=out,records=data['finer']),indent=1))
if __name__=='__main__':finecheck()
