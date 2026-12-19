from calc import *
raw={}
for R in (37,43,53,67,79):
 for d in (1,2,4,16,64):
  raw[f'{R}/{d}']={tag:calc(tag,R,d) for tag in tags}
  print('done',R,d,flush=True)
Path('held.json').write_text(json.dumps(raw))
