import itertools
with open('summary.txt','w') as out:
 print('N smooth law mean max_pot_error max_force_error',file=out)
 for path in ('green','corrected'):
  for key,rows in itertools.groupby(open(path+'.txt').readlines()[1:],lambda r:tuple(r.split()[:3])):
   a=list(rows)
   print(*key[:2],key[-1] if path=='green' else 'root',a[0].split()[4],*[round(max(abs(float(r.split()[k])-1) for r in a),8) for k in (6,7)],file=out)
