from estimators import *
def score(tag,mode,band,pad,old=False):
 f=Path(tag)/f'tour_{mode}_.02_1_240.txt' if not old else Path('../../round792/mixing')/f'tour_{mode}_.04_1_240.txt'
 return evaluate(f,band,pad)
for tag,u in [('weak',.736858),('mixed',.736863),('pure',.739533),('old',.737011)]:
 for band,pad in [([.23,.55],96),([.18,.63],128),([.25,.5],80)]:
  try:b,r=[score(tag,m,band,pad,tag=='old') for m in ['boost','rest']]
  except FileNotFoundError:continue
  pred=np.sqrt(1-(b[:,0,None]/[c,.73955878 if tag!='old' else .739785923,u])**2)
  ratio=b[:,1:4]/r[:,1:4]
  print(tag,band,'v block delay raw positive errors common acoustic projected inferred')
  print(np.round(np.column_stack([b[:,0],ratio,b[:,4],ratio[:,0,None]-pred,b[:,0]/np.sqrt(1-ratio[:,0]**2)]),7))
