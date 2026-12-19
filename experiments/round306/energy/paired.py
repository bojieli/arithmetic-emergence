from run import *
def paired(z):
    u={(r['n'],r['i'],r['j'],r['k']):r for r in z}
    rows=[]
    for n in [48,60]:
        for k in range(4):
            if (n,1,0,k) not in u:continue
            sig=lambda i,j:u[n,i,j,k]
            spread=max(peak(math.remainder(a-b,2*math.pi) for a,b in zip(sig(1,0)['obs'],sig(1,j)['obs'])) for j in range(12))
            null=max(peak(sig(1,j)['obs']) for j in range(12))
            print(n,k,'free and spread',null,spread)
            for i in (0,2,3):
                if (n,i,0,k) not in u:continue
                for j in range(12):
                    a,b=sig(i,j),sig(1,j)
                    err=peak(math.remainder(x-y,2*math.pi) for x,y in zip(a['delta'],b['delta']))/a['scale']
                    rows.append(dict(n=n,k=k,i=i,j=j,original=a['err'],paired=err,control=null,spread=spread,passed=err<.02))
                v=rows[-12:];print('case',i,'error before and after',max(x['original'] for x in v),max(x['paired'] for x in v))
    return rows
if __name__=='__main__':
    if '--partial' in sys.argv:paired(analyze(6,True)+analyze(7,True))
    else:
        x=paired(json.loads(Path('results.json').read_text()))
        assert len(x)==288
        Path('paired.json').write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
