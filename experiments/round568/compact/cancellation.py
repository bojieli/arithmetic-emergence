from invert import *
import json
labels=json.load(open('sealed.json'))['cases']
L,R=(np.array([complex(*b[k]) for b in labels]) for k in ('left','right'))
pred=[line.split() for line in open('../projection/prediction.txt') if line.startswith('cpu280 ') and ' full ' in line]
A,B=(np.array([complex(row[j]) for row in pred]) for j in [3,4])
S=(L+R)/2;D=(R-L)/2
T=(A+B)/2;H=(B-A)/2
rates=np.array([float(row['true']) for row in csv.DictReader(open('scores.csv')) if row['method']=='cpu280_full'])
e=predict(S,D)-rates
linear=F*(T-S).real+G*(T-S).imag
power=QS*(abs(T)**2-abs(S)**2)+QD*(abs(H)**2-abs(D)**2)
print('common and differential complex gain',np.vdot(S,T)/np.vdot(S,S),np.vdot(D,H)/np.vdot(D,D))
print('known-amplitude timing error, estimated linear, estimated quadratic, final error')
print(np.stack([e,linear,power,e+linear+power],axis=1))
print('averages',e.mean(),linear.mean(),power.mean(),(e+linear+power).mean())
