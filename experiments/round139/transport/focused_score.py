from timing import *
for f in [1,0]:
 print('focus',f)
 scoring([(j[:9],r)for j,r in json.load(open('focus.json'))if j[-1]==f])
