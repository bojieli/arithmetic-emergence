from predictor import *
f=json.loads(Path('forecast.json').read_text())
t=f['T'];P=t[-1]//2;q=t.index(P)
out=[]
for r in json.loads(Path('results.json').read_text())[::4]:
    obs=[complex(*v) for v in r['obs']]
    pred=[complex(*v) for v in f['F'][r['j']]]
    lo=hi=q
    while abs(obs[lo-1])<.001:lo-=1
    while abs(obs[hi+1])<.001:hi+=1
    left=(t[lo-1],t[lo]);right=(t[hi],t[hi+1])
    W=(right[0]-left[1],right[1]-left[0])
    p=r['predwidth']
    ok=left[0]<=p[0]<=left[1] and right[0]<=p[1]<=right[1]
    v=dict(j=r['j'],left=left,right=right,width=W,bracketed=ok,sampled_error=max(abs(x-y) for x,y in zip(obs,pred)))
    print(v);out.append(v)
Path('brackets.json').write_text(json.dumps(out,indent=2)+'\n')
