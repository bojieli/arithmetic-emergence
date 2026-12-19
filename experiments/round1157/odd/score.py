from decimal import Decimal as D,getcontext
import csv
getcontext().prec=100
allrows=list(csv.DictReader(open('sites.csv')))
assert len(allrows)==156
rows={(int(r['N']),int(r['hop']),D(r['b']),int(r['j']),D(r['dt']),int(r['digits'])):{k:D(v) for k,v in r.items()} for r in allrows}
print('N hop b peak@12 ratio10/11 ratio11/12 fineRatio relPrecision relDt slope coefficient relMixedError')
out=[]
for N in [5,7,9]:
 for h in [1,2]:
    for b in [D('0'),D('.1')]:
        def row(j,fine=0,prec=80):return rows[N,h,b,j,D('.025' if fine else '.05'),prec]
        def e(j,*args):return row(j,*args)['eps']
        hit=row(12);m=hit['m'];n=hit['n'];K=N//2
        coeff=hit['eps']/hit['A']**(N-2 if not b else 1)
        pred=N*(n*n+m*m/2)*b*b/((m+K*n*b*b)*(m+2*n))
        expected=2**(N-2 if not b else 1)
        ratios=[e(10)/e(11),e(11)/e(12),e(11,1)/e(12,1)]
        prec=max(abs(e(j)/e(j,0,110)-1) for j in [11,12])
        step=max(abs(e(j)/e(j,1)-1) for j in [11,12])
        power=ratios[1].ln()/D(2).ln()
        err=coeff/pred-1 if b else D(0)
        print(N,h,b,*[f'{v:.8g}' for v in [hit['eps'],*ratios,prec,step,power,coeff,err]])
        out.append((max(abs(v/expected-1) for v in ratios),prec,step,abs(err)))
print('max deviations',*[f'{max(col):.8g}'for col in zip(*out)])
print('max energy drift',max(r['dE'] for r in rows.values()))
for ratio,prec,step,err in out:assert ratio<D('.02') and prec<D('1e-8') and err<D('.02')
