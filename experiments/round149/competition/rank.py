import json,sys
def measures(z,key):
 r=z[key]
 lower=min(v[t][0]for v in r for t in ('charge','intensity'))
 upper=min(v[t][1]for v in r for t in ('charge','intensity'))
 err=max(abs(v.get('ratio',99)-1)for v in r[1:])
 valid=all(v.get('ageError',99)<.01 and v['minStep']>0 and v['speed']<1 for v in r)
 return dict(lower=lower,upper=upper,ratioError=err,valid=valid,margin=min(lower-.50,.05-err) if valid else -100)
def scores(z):
 a=measures(z,'center');b=measures(z,'predicted')
 return [z['s'],z['mu'],z['M'],z['L'],min(a['margin'],b['margin']),a['margin'],b['margin'],a['lower'],b['lower'],a['ratioError'],b['ratioError'],z.get('sx',z['s']),z.get('mx',z['mu'])]
if __name__=='__main__':
 data=sum([json.load(open(t+'.json')) for t in sys.argv[1:]],[])
 rows=list(map(scores,data))
 for i in (4,5,6):
    print(i,len(rows),sum(z[i]>=0 for z in rows))
    for z in sorted(rows,key=lambda z:-z[i])[:4]:print(*[round(x,5)for x in z])
