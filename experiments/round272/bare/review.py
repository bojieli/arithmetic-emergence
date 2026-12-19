from run import *
def summarize(rows):
    nulls=[peak(r['obs'])/r['initial'] for r in rows if r['group']=='free']
    threshold=max([1e-10]+[20*x for x in nulls])
    print('threshold',threshold)
    for g in ('primary','prepared','negative','phase','volume','detuned','free'):
        z=[r for r in rows if r['group']==g]
        a=[r for r in z if r['relative']>threshold]
        print(g,len(z),len(a),max([0.]+[r['error'] for r in a]),[r['i'] for r in a if r['error']>.1 or not r['sign']])
    for i in range(0,len(rows),8):
        if i+2>=len(rows):break
        a,b,c=rows[i:i+3]
        print(a['n'],b['doubling'],a['relative'],b['relative'],b['error'],b['obs'][-1]/c['obs'][-1],b['expected'][-1]/c['expected'][-1])
if __name__=='__main__':summarize(calculate())
