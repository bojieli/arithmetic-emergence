import sys
sys.path.insert(0,'../../round678/rotation')
from expanded import *
def inputs():
    check()
    C,Z=gen()
    earlier={int(r['index']) for r in csv.DictReader(open('../../round678/rotation/predictions.csv'))}
    i=0
    for p,q in pairs(Z):
        if calculate(C[p])[1]>=calculate(C[q])[1]:continue
        assert not earlier.intersection([p,q])
        i+=1
        v=Z[q]-Z[p]
        assert v[0]>.08 and v[1]>.07 and v[3]<-.0015 and abs(v[2])<.035 and v[4]<0 and v[5]<0
        for label,k in zip('ab',[p,q]):
            yield f'orbit{i}{label}',k,Z[k],C[k]
    assert i==4
if __name__=='__main__':
    with open('predictions.csv','w') as f:
        write=csv.writer(f,lineterminator='\n').writerow
        write(['case','index','quartic','overlap','gradient','drive','bare','second','translation_only',*[f'{q}{j}' for j in range(5) for q in ('re','im')]])
        for tag,k,s,c in inputs():
            X=make(c)
            with open(tag+'_1e-05.bin','wb') as fp:
                idx.tofile(fp);w.tofile(fp);X.tofile(fp)
            write([tag,k,*s,calculate(c)[1],*c.copy().view(float)])
