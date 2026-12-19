from budget import *
r=json.load(open('results.json'));z={x['name']:x for x in r}
print('count',len(r),'max rate error',max(abs(x['differential']['remainder']) for x in r))
for x in r:
 if x['k']:
    print(x['name'],*[f'{u:+.7g}' for u in [x['shift'],x['lab'],*x['differential'].values(),*x['altered'].values()]])
for k in ('control_20_15','half_20_15','double_20_15'):
 print(k,z[k]['local_error'],z[k]['differential']['remainder'])
