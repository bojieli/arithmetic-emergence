import csv
def read(g):return list(csv.DictReader(open(g+'.csv')))
base=read('base');fine=read('fine')
ink='#102F43';quiet='#445E6C';red='#B94720';teal='#007972';fog='#F9F8F2'
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 565" width="1080" height="847.5">',f'<rect width="100%" height="100%" fill="{fog}"/>']
def text(x,y,s,size=19,color=ink,weight=400,anchor='start'):
 svg.append(f'<text x="{x}" y="{y}" font-family="sans-serif" font-weight="{weight}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,X,Y,c,w):
 svg.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
 svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
text(26,39,'Moving the sensor moves the largest error',30,ink,650)
text(26,70,'Wide packet at speed .5  ·  time step .05  ·  errors in ppm',20,quiet)
x=lambda v:214+float(v)*.392
for y,label,color in [(104,'Original interval 2393–3548',teal),(131,'Worst interval of at least 1000 proper units',red)]:
 dot(33,y-6,color);text(48,y,label,19,color,600)
for v in [0,250,500,750,1000]:
 line(x(v),174,x(v),478,ink if v==500 else '#DBDFDE',1.7 if v==500 else 1)
 text(x(v),166,str(v),17,ink if v==500 else quiet,600 if v==500 else 400,'middle')
for j,(k,label) in enumerate([(0,'Nominal path'),(1,'Centroid'),(3,'Inner radius 20'),(7,'Past 101 records'),(8,'Delayed sensor')]):
 row=base[k];y=200+j*61
 text(26,y+5,label,19,ink,550)
 for key,c,dy in [('winner',teal,-9),('worst',red,10)]:
  val=float(row[key])
  line(x(0),y+dy,x(val),y+dy,c,7);dot(x(val),y+dy,c)
  text(x(val)+11,y+dy+6,str(round(val))+('†' if j==4 and key=='winner' else ''),17,c,650)
text(26,508,'Each detector misses 500 ppm somewhere in the run.',20,ink,600)
text(26,538,'† The original pair spans 999.4 units on this path and is illustrative.',17,quiet)
svg.append('</svg>')
open('comparison.svg','w').write('\n'.join(svg))
