from dispatch import *
def groupings():
    out={}
    for row in batches():
        for n,c in row:
            out.setdefault((c['d'],c['period']),{})[n]=c
    return out
def evaluate(groups):
    for (d,L),runs in groups.items():
        selected={k:v for k,v in runs.items()if (base/(k+'.bin')).exists()}
        if not selected or not any(c['mode']=='rest' for c in selected.values()):continue
        out={}
        for n,c in selected.items():
            if L!=50:continue
            refdata=data.decode_file(prior/(n+'.bin'),c['h'])
            newdata=data.decode_file(base/(n+'.bin'),c['h'])
            assert (prior/(n+'.txt')).read_bytes()==(base/(n+'.txt')).read_bytes()
            dif=0
            for x,y in zip(refdata,newdata):
                assert x.keys()==y.keys()
                for tick in x:
                    assert x[tick][0]==y[tick][0]
                    dif=max(dif,max((abs(a-b) for a,b in zip(x[tick][1],y[tick][1])),default=0.))
            assert dif<1e-7
            print('prefix residual',n,dif);out[n]=dif
        if out:
            (base/'crosscheck.json').write_text(json.dumps(out,indent=1)+'\n')
            continue
        library=analyze.external()
        fn=analyze.external
        analyze.external=lambda:library
        analyze.cases=lambda smoke:selected
        os.chdir(base)
        try:
            q=analyze.analyze(False)
            (base/f'd{d}L{L}.json').write_text(json.dumps(q,indent=1,allow_nan=False)+'\n')
        finally:
            os.chdir(blind)
            analyze.external=fn
if __name__=='__main__':
    groups=groupings()
    if len(sys.argv)>1:groups={k:q for k,q in groups.items()if f'd{k[0]}L{k[1]}'in sys.argv}
    evaluate(groups)
