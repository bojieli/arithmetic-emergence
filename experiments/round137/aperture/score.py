import json
from collections import defaultdict
def report(rows):
 grouped=defaultdict(list)
 for r in rows:
  grouped[r['tag'],r['t'],r['p'],r['R']].append(r)
 def summary(rr,i):
  active=[r for r in rr if r['target']!=None]
  quiet=[r for r in rr if r['target']==None]
  return '/'.join(map(str,[sum(r['dec'][i]==r['target'] for r in active),sum(r['dec'][i]!=None and r['dec'][i]!=r['target'] for r in active),sum(r['dec'][i]!=None for r in quiet)]))
 print('tag time placement radius count control neutral strict clockFraction clockAbsolute uncorrected, entries correct/wrong/false')
 for k,rr in grouped.items():
  print(*k,len(rr),sum(r['target']==None for r in rr),*(summary(rr,i) for i in range(5)))
if __name__=='__main__':report(json.load(open('results.json')))
