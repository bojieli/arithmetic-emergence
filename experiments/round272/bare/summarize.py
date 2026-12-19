from run import *
rows=calculate()
g=json.loads(Path('schedule.json').read_text())
threshold=max([1e-10]+[20*peak(z['obs'])/z['initial'] for z in rows if z['group']=='free'])
rows1=[z for z in rows if z['relative']>threshold]
print('resolved',len(rows1),'passes',sum(x['error']<.1 and x['sign'] for x in rows1))
for j in range(0,40,8):
    a,b,c,d,e,f,h,i=rows[j:j+8]
    print(a['n'],*[format(v,'.6g') for v in (g[j]['delta'],g[j]['beat'],a['relative'],b['relative'],b['doubling'],b['obs'][-1]/c['obs'][-1],b['expected'][-1]/c['expected'][-1],
           peak(d['obs'])/peak(c['obs']),abs(b['obs'][-1]-e['obs'][-1])/peak(c['obs']),c['raw'],c['uniform'])])
for k in ('raw','uniform'):print(k,max(z[k] for z in rows))
print('free',max(peak(z['obs'])/z['initial'] for z in rows if z['group']=='free'))
print('phase cancellation', [(z['i'],z['error']) for z in rows if z['group']=='phase'])
