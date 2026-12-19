import math,json
keys=json.load(open('key.json'))
def score(data):
 for sig,batch in data:
  for inside in (True,False):
   results=[]
   for truth,pred in zip(keys,batch,strict=True):
    m,q,w,b,g=truth;r=m//math.gcd(m,q)
    if (w not in [18,26])!=inside:continue
    mh,rh,wh,bh,gh,accept,e,best,gap,held=pred
    right=[m,r,w,b]==pred[:4] and abs(g-gh)<1e-7
    results.append([mh==m,rh==r,wh==w,bh==b,right,accept and right and held<1e-5,accept and not right,not accept,abs(g-gh),best,gap,held])
   print(sig,'in' if inside else 'out',len(results),'m r w b joint pass wrong abstain',*[sum(l) for l in list(zip(*results))[:8]])
   print('max gamma max-fit min-gap max-forecast',*(f'{fn(x):.5g}' for fn,x in zip([max,max,min,max],list(zip(*results))[8:])))
if __name__=='__main__':score(json.load(open('pred.json')))
