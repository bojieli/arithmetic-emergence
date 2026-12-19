from draw import *
import csv
rows=list(csv.DictReader((here.parents[2]/'round1178/exchange/dispersion.csv').open()))
r=[e for e in rows if e['n']=='8' and e['varying']=='0' and e['kind']=='exchange']
assert len(r)==4
start(936,'How close are the wave speeds?','Largest gap from the reference across 125 wave modes')
text(48,218,'Without exchange',35,N,'bold','lm')
text(970,218,'32,900 parts per million',35,R,'bold','rm')
line(44,267,980,267)
text(46,316,'Exchange rate',31,gray,'normal','lm')
text(970,316,'Gap in parts per million',31,gray,'normal','rm')
for i,e in enumerate(r):
 y=395+i*94
 gap=float(e['maxGap'])*1e6
 text(102,y,e['r'],38,N)
 box(207,y-22,764,y+22,soft,5)
 box(207,y-22,207+557*gap/260,y+22,T,4)
 text(958,y,f'{gap:.2f}',37,T,'bold','rm')
line(44,753,980,753)
text(48,811,'Doubling the rate reduced the gap about fourfold.',36,N,'bold','lm')
text(48,875,'Weak waves in one repeating cell of eight spatial links.',33,gray,'normal','lm')
save('exchange')
