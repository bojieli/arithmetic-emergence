import score,json,math
for case,data in json.load(open('joint.json')).items():
 print(case)
 if case!='original':
  score.keys=json.load(open('new-key.json'))
 score.score(data)
 for noise,batch in data:
  p=[(v,k)for v,k in zip(batch,score.keys,strict=True) if v[5] and k[2] not in (18,26)]
  print('accepted',noise,len(p),'wrong geometry or m,r',sum(v[:4]!=[k[0],k[0]//math.gcd(*k[:2]),*k[2:4]] for v,k in p),'strength out',sum(abs(v[4]-k[4])>=1e-7 for v,k in p))
