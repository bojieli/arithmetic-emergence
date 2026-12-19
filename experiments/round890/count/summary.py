from count import *
rows=list(csv.DictReader(open('scores.csv')))
print('site counter mask method slopes RMS 720 1080 flips last')
for r in rows:
 if (r['mask']=='dense' and ((r['counter']=='charged' and r['site']=='0') or r['method'] in ['W4','avg4','W8d3','index4'])) or (r['mask'].startswith('stride') and r['method'] in ['W4','avg4','W8d3','index4']):
    print(*[r[q]for q in ['site','counter','mask','method']],*[round(float(r[q]),1)for q in ['a','b','c','rms','early','last','flips','final']])
for mask in ['gap2','gap5']:
 print('mask method median slopes rms, sign, near, age end')
 for name in ['W2','W3','W4','M4','avg4','W6','W4d1','W8d3','index4','whole','raw']:
    sub=[z for z in rows if (z['mask'],z['method'])==(mask,name)]
    print(mask,name,np.round(np.median([[float(z[q])for q in ['a','b','c','rms']]for z in sub],0),1),*[sum(int(z[q])for z in sub)for q in ['sign','near','end']])
