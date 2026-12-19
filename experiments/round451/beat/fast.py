exec(open('radcheck.py').read().split('for f in sorted')[0])
import json
a,d=json.load(open('fast.json'))
t,q=np.array(d).T
assert np.allclose(t,np.arange(len(t))*.4)
print('t_end',t[-1],'Q',np.ptp(q))
for stride in (1,25,250):
 print('Q dt',stride*.4,peaks(q[::stride],stride*.4))
_,_,r=json.loads(open('data.jsonl').readlines()[1])
print('max mismatch J44 reference',np.max(abs(q[::25]-np.array([x['N1']+x['N2'] for x in r[:len(q[::25])]]))))
