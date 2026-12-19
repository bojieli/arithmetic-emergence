from local import *
import csv
p=json.load(open('sealed.json'))['cases']
model0=Response()
for mode in ['compact_cal_origin','compact_linear_origin','compact_raw_origin','compact_cal_minus']:
    rows=[l.split() for l in open('compact.txt') if l.startswith(mode+' ')]
    print(mode,'half sum and half difference errors, difference power error, power timing error ppm, total projected timing error ppm at inferred D')
    for j,row in enumerate(rows):
        l,r=map(complex,row[3:5])
        a,b=(l+r)*.5,(r-l)*.5
        x=params(p[j])
        u,v=complex(*x[:2]),complex(*x[2:])
        z=model0.weights(float(row[2]))@model0.F
        print(j,abs(a-u),abs(b-v),abs(b)**2-abs(v)**2,z[4]*(abs(b)**2-abs(v)**2),z@(even(a,b)-even(u,v))[:5])
