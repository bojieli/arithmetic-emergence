from analyze import *
f=next(Path('../ae1560').glob('*_3801.raw'))
data=run(str(f))
assert data['delta']==0
for row in data['rows']:
 if row['eps']==.01:print(row)
