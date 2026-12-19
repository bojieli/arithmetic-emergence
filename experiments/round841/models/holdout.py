from compare import *
def incoming():
    rows=[]
    base=Path('../../round844/speed')
    for mode in ['.10','.25','.40','.48']:
        f=base/f'balanced_{mode}_.02_0_240.txt'
        if not f.is_file():continue
        log=f.with_suffix('.log')
        retention=np.nan
        if log.exists():
            w=np.loadtxt(log,usecols=(4,))
            if len(w)==2:retention=w[-1]/w[0]
        for lo,hi,clock,tracker in variants():
            v,r,w=measurement(f,path('weak','0'),lo,hi,clock,tracker)
            a=records(lo,hi,clock,tracker)
            x=(v/U)**2
            row=dict(mode=mode,lo=lo,hi=hi,clock=clock,tracker=tracker,v=v,r=r,retention=retention)
            for name,(F,inv) in laws.items():
                for typ in ['free','anchor','boost','two']:
                    b,d=fit(a,name,typ)
                    row[name+'_'+typ]=F(x*b+d*x*x)-r
            rows.append(row)
    return rows
if __name__=='__main__':
    rows=incoming()
    if not rows:
        print('Awaiting local R844 records.')
        exit()
    save('holdout',rows)
    forecast=list(csv.DictReader(open('forecast.csv')))
    print('Primary windows: signed prediction minus observation')
    for row in rows:
        if (row['lo'],row['hi'],row['tracker'])!=(40,200,'primary')or row['clock']=='raw':continue
        print(row['mode'],row['clock'],'v,r,ret',row['v'],row['r'],row['retention'])
        for typ in ['free','anchor','boost','two']:
            print(typ,*(f"{name}={row[name+'_'+typ]:.7f}" for name in laws))
        for f in forecast:
            if f['clock']==row['clock'] and float(f['k'])==float(row['mode']):
                print('unconditional',f['source'],'velocity error',float(f['v'])-row['v'],'rate error',float(f['sqrt_anchor'])-row['r'])
    print('RMS and peak across available W holdouts, primary causal plus range over variants')
    for typ in ['free','anchor','boost','two']:
        sets=[[z for z in rows if (z['lo'],z['hi'],z['clock'],z['tracker'])==t] for t in variants()]
        rms=[]
        for name in laws:
            err=np.array([[x[name+'_'+typ]for x in r]for r in sets])
            rms.append(np.sqrt((err**2).mean(axis=1)))
            print(typ,name,rms[-1][0],np.max(abs(err[0])),min(rms[-1]),max(rms[-1]))
        print('variant wins',np.bincount(np.argmin(np.array(rms),axis=0),minlength=len(laws)))
