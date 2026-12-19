import json,math
P='../../round150/universality/checkpoint169/'
summary=json.load(open(P+'summary.json'))
compare=json.load(open(P+'comparison.json'))['control']
rows=[]
for grid in ['main','fine']:
 for field in ['intact','neutral']:
  for k in [25,50]:
   y=summary[grid]['interharmonic']
   x,z=[y[str(i)][field]['dv'] for i in [k,-k]]
   e=[(x[n]+z[n])/2 for n in ['one','two']]
   o=[(x[n]-z[n])/2 for n in ['one','two']]
   def discrepancy(a,b):return 2*abs(a-b)/(abs(a)+abs(b))
   d=[discrepancy(*v)for v in [e,o]]
   block=compare[grid]['velocity_comparison'][str(k)][field]
   for mode,pair in zip(['even','odd'],[e,o]):
    for name,v in zip(['first','second'],pair):assert math.isclose(block[name][mode],v,rel_tol=1e-12)
   de=e[0]-e[1];do=o[0]-o[1]
   f=do*do/(de*de+do*do)
   assert math.isclose((x['one']-x['two'])**2+(z['one']-z['two'])**2,2*(de*de+do*do))
   rows.append([grid,field,k,e,o,d,f])
   print(grid,field,k,*[round(v,4)for v in d+[f]])
json.dump(rows,open('results.json','w'))
