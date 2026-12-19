from predict import *
def main():
 x=read('predictions');assert x==predict()
 rows=x['rows']
 if Path('corrected_input.json').exists():
  runs=read('corrected_input')['rows']
  for r in x['moving']:
   t=next(z for z in runs if z['i']==r['i'] and z['d']==r['d'])
   rows.append(dict(**r,obs=t[['full','blend'][r['law']]]['normalized']))
 summary={};checks={'coeff':x['coeff'],'maxchange':x['maxchange']}
 for f in sorted(set(z['family'] for z in rows)):
  for law in (0,1):
   w=[z for z in rows if z['family']==f and z['law']==law];name=f+'_'+str(law)
   tol=.03 if f in ('primary','reserved') else .01
   d={}
   for k in w[0]['pred']:
    a=[abs(z['obs']-z['pred'][k]) for z in w]
    d[k]=dict(n=len(a),rms=rms(a),maximum=max(a),failed=rms(a)>=tol)
   summary[name]=d
   print(name,d['measured'])
 Path('corrected_results.json').write_text(json.dumps(dict(checks=checks,summary=summary,rows=rows),indent=2)+'\n')
if __name__=='__main__':main()
