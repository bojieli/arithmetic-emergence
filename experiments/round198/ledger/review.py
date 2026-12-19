from run import *
d=evaluate('--partial' in sys.argv)
r=d['rows']
def emit(label,z):
    if not z:return
    print(label,len(z))
    for k in ('calibration','peak','peak_mean','action','local_relative','uniform'):
        print(k,max(x['accuracy'][k] for x in z),end=' ')
    print()
    if any(not x['transfer'] for x in z):
        print('free',max(x['estimates']['free']['relative'] for x in z));return
    print('local/transfer',max(x['accuracy']['transfer_relative'] for x in z))
    print('fraction',span([x['fraction'] for x in z]),'zero/transfer',span([x['peak_zero']/x['transfer'] for x in z]))
    for name in ('free','instant','centered','averaged'):
        print(name,*(span([x['estimates'][name][k] for x in z]) for k in ('relative','vs_neutral','vs_angular')))
    print('transport',*(span([x['transport'][k] for x in z]) for k in ('transported','generated','outer_fraction')))
for g in ('free','primary','box','strong','pair','strong_pair','finer'):
    emit(g,[x for x in r if x['group']==g])
for n in [1,2,4,8]:
    emit('primary_'+str(n),[x for x in r if x['group']=='primary' and x['n']==n])
for x in d['orders']:
    print('order',x['group'],x['n'],x['law'],x['q'],*[f'{x["exponent"][j]:.4g}' for j in ['free','instant','centered','averaged']])
for x in d['comparisons']:print(x)
