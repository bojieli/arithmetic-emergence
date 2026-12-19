from analyze import *
table=list(csv.DictReader(open('beat.csv')))
rows=[]
for a in table:
 name=a['name']
 if not name.startswith(('longcancel','longboost','longcontrol','longboth','long16','long20')):continue
 b=next(r for r in table if r['name']=='long'+a['R'])
 row=dict(name=name,R=a['R'])
 for k in ('highpower','lowpower','beatpower','lowerbeatpower','fullpower','rate0','rate1','rate2','rate','slopeJ'):
  row[k]=float(a[k])/float(b[k])
 for k in ('coreJ','totalJ','startJ','startE','binerr','lowbinerr','beatfreq','lowerbeatfreq','basefreq','highfreq','lowfreq'):row[k]=float(a[k])
 rows.append(row)
write(rows,'contrast.csv')
print('name P_high P_low neutral_beat neutral_lowerbeat full rate0 rate1 rate2 rate J_slope coreJ binerr lowbinerr')
for row in rows:print(row['name'],*['%.6g'%row[k] for k in ('highpower','lowpower','beatpower','lowerbeatpower','fullpower','rate0','rate1','rate2','rate','slopeJ','coreJ','binerr','lowbinerr')])
