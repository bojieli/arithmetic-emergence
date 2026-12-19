from run import *

d=evaluate('--partial' in sys.argv)
print('controls',d['calibration'])
for key in ('primary','both','opposite','swapped','fine'):
    if key not in d:continue
    a=d[key];print(key,a['n'],a['valid'])
    for q in ('impulse','phase','overlap'):
        print(q,a[q]['sign'],{x:(round(t['max']*100,4),round(t['median']*100,4),t['passes']) for x,t in a[q].items() if x!='sign'})
    for law in ['blend','full']:
        print(law,{x:(round(t['max']*100,5),t['passes']) for x,t in a[law].items() if x!='checks'})
        if key=='primary':print(a[law]['checks'])
    if key=='primary':
        for q in ['G','I','probe_factor']:
            print(q,{x:(round(t['max']*100,4),t['passes']) for x,t in a['diagnostics'][q].items()})
if d['direction']:
    print('direction',len(d['direction']),[(k,max((q[k],q['ids']) for q in d['direction'])) for k in ('phase','impulse','overlap')])
for r in d['rows']:
    if r['group']=='blank':print('blank',r['blank'])
    if r['group']=='grid' and r['source']==r['probe']:
        print(r['index'],r['source'],r['probe'],r['measured']['impulse'],*[r['forecasts']['impulse'][q]['predicted'] for q in ('limit','plane','packet','calibrated')])
