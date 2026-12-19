from score import *
raw=np.genfromtxt('data.txt',names=True)
# Independent accounting via fixed first 16 ticks immediately prior to the first proposal.
initial={}
for seed in range(16):
 p=np.frombuffer(bytes.fromhex(ref[seed]),'u1')
 b=T[p]
 s=np.ones_like(b)
 stock=np.zeros(N)
 for j in range(16):
    F=s*b
    da=np.roll(F,1,0)-F
    db=np.roll(F,-1,0)-F
    ds=.22*(da+db)
    stock+=(.22*(da**2+db**2)-b*ds**2).mean(1)/N
    s+=ds
 assert abs(.9495-np.mean(b*s*s)-sum(stock))<1e-13
 initial[seed]=sum(stock)
print('before first switch max min credit',max(initial.values())*.9,min(initial.values())*.9)
def verify(data):
 credited=[a['eta']*(initial[int(a['seed'])] if a['ticks']==-16 and a['sweep']>0 else a['diss']) for a in data]
 for name,v in [('store',credited-data['cash']-data['spent']),('heat',data['diss']-credited-data['heat']),('strain',data['initial']+data['spent']-data['diss']-data['E']),('total',data['initial']-data['E']-data['heat']-data['cash'])]:
    print(name,max(abs(v)))
    assert max(abs(v))<1e-10
    assert min(data['cash'])>=0 and min(data['E'])>0 and min(data['heat'])>=0
 d=data[(data['eta']<1)&(data['ticks']!=-16)]
 assert np.all(d['spent']<=(d['eta']*(d['initial']-c*c)/(1-d['eta']))+1e-12)
 print('largest budget fraction, eta=.9',max(d['spent']/(9*(d['initial']-c*c))))
verify(raw)
p=raw[(raw['eq']==0)&(raw['sweep']==10)&(raw['window']==6)&(raw['ticks']==16)&(raw['eta']==.9)]
a=p[p['sensor']==1];r=p[p['sensor']==0]
print('paired ratios by 10,50,90 quantile')
for m in ['gap','Wrms','allMax','speciesMax']:
 print(m,np.quantile(a[m]/r[m],[.1,.5,.9]))
print('primary means',' '.join(f'{m}={np.mean(a[m]):.9g}' for m in ['initial','E','spent','diss','cash','heat','K']))
print('primary counts',' '.join(f'{m}={np.sum(a[m]):.9g}' for m in ['eligible','requested','broke','accepted','uphill']))
print('long runs')
z=evaluate(["long.txt"],"longdata.txt")
verify(z)
for row in open('primary.txt').readlines()[1:]:
 t=row.split()
 if int(t[0])<8 and t[1]=='0' and t[3] in ('0.9','1'):
    assert row in open('long.txt').readlines()
for h in [.9,1]:
 for mode in [0,1]:
    old=np.zeros(8)
    for time in [10,25,50,100]:
        a=z[(z['eta']==h)&(z['sensor']==mode)&(z['sweep']==time)]
        print(h,mode,time,*(f'{np.median(a[x]):.7g}' for x in ['accepted','spent','cash','heat','gap','Wrms']),sum(a['accepted']==old))
        old=a['accepted']
assert min(z['least'])>=0 and not z['returned'].any()
for h in [.9,1]:
 for mode in [0,1]:
    t=z[(z['eta']==h)&(z['sensor']==mode)&(z['sweep']==100)]
    base=z[(z['eta']==h)&(z['sensor']==0)&(z['sweep']==100)]
    print(h,mode,'W<neutral',sum(t['Wrms']<base['Wrms']),'K<neutral',sum(t['gap']<base['gap']),'W<1%',sum(t['Wrms']<.01),'all<1%',sum(t['allMax']<.01),'distinct',np.median(t['distinct']))
for tag in ('strict','rng'):
 print(tag)
 q=evaluate([tag+'.txt'],tag+'data.txt')
 print('maximum credit from negative switch costs',q['returned'].max())
 report(q)
