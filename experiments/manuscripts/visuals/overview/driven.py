from draw import *
import csv
rows=list(csv.DictReader((here.parents[2]/'round1211/together/long.csv').open()))
a,=[r for r in rows if (r['h'],r['kind'],r['sensor'],r['end'])==('0.0625','1','energy','208')]
start(889,'Two rhythms in one moving wave','Elapsed time after the external force switched off')
for i,(label,k,col) in enumerate([('Laboratory',None,gray),('Predicted from motion','age',N),('First rhythm','k1',T),('Second rhythm','k2',T)]):
 y=250+96*i
 text(50,y,label,37,col,'bold','lm')
 text(969,y,f'{float(a[k]) if k else 80:.4f}',43,col,'bold','rm')
 line(50,y+48,972,y+48)
text(50,682,'How far apart were the two readings?',40,N,'bold','lm')
text(50,768,f"{abs(float(a['k1'])-float(a['k2'])):.4f} time units",51,T,'bold','lm')
text(50,842,'Both phases were measured at the center of energy.',33,gray,'normal','lm')
save('driven')
