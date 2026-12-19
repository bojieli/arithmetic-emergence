from single import *
cases={.47:data,-.47:{},.01:{}}
for j,a,b,p in map(json.loads,open('polarity.jsonl')):
 tag,w,g,h,off,pair=j
 bound=reach(w,'full');assert a[:bound]==b[:bound]
 cases[h][w]=(a,b)
cases['paired']={w:[[x-y for x,y in zip(a,b)]for a,b in zip(data[w],cases[-.47][w])]for w in data}
res=[]
for h,records in cases.items():
 for nt in (70,140):
  results=[]
  for w,pair in records.items():
   for q,x in enumerate(pair):
    s,m=decide(x,nt)
    ref=[v/x[0]for v in x[1:nt+1]]
    def err(k):return max(abs(a-b)for a,b in zip(ref,bank[w,k][1:]))
    correct=err(q)<err(1-q)
    results.append((s==(w,q),s!=None and s[1]==q,correct,m,err(q)))
    res.append([h,nt,w,q,s,m,err(q),err(1-q)])
  print('summary',h,nt,'joint,wrap,known W,minimum normalized margin,maximum normalized residual',*[sum(k[i]for k in results)for i in range(3)],min(k[3]for k in results),max(k[4]for k in results))
Path('comparison.json').write_text(json.dumps(res,separators=(',',':')))
