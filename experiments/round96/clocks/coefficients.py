from compare import *
def main():
 d=json.loads(Path('results.json').read_text())['rows']
 p=json.loads(Path('derivatives.json').read_text())['predictions']
 out={}
 for k in ['A0_drift','A1','A2']:
  out[k]=max(comp[k] for r in p for comp in r['terms'])
 for name in ['wide','thin']:
  out[name]={}
  for mode in ['fixed','shifted']:
   a=[x['clock'][name][mode] for x in p[:16]]
   b=[x['clock'][name]['phase' if mode=='fixed' else 'tracked'] for x in d[:16]]
   out[name][mode]=dict(endpoint=error([x[-1] for x in a],[x[-1] for x in b]),max_trace_error=max(abs(x-y) for t,u in zip(a,b) for x,y in zip(t,u)))
  for k in ['odd','vacuum']:
   out[name][k+'_residual']=max(abs(x-y) for r,s in zip(d[:16],p[:16]) for x,y in zip(r['clock'][name][k],s['clock'][name][k]))
 out['motion']=error([r['delta'][-1] for r in p[:16]],[r['delta'][-1] for r in d[:16]])
 # Repeated amplitude controls have nominally identical input phases and speeds.
 out['control_errors']=[dict(tag=d[i]['case']['name'],pair=d[i]['case']['pair'],q1=d[i]['case']['q'],q2=d[i]['case']['q2'],phase=d[i]['clock']['wide']['fixed'],difference=d[i]['clock']['wide']['fixed']-p[i]['clock']['wide']['fixed'][-1]) for i in range(16,24)]
 assert out['A0_drift']<1.e-12 and out['A1']<1.e-14 and out['A2']<1.e-14
 Path('coefficients.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
