from kit import *
import kit as g
import sys
def dial(x,y,r,col,z,highlight=False):
 glow(x,y,r*1.7,col,.25)
 circle(x,y,r,'#0e1f37',shade(D,col,.4),4)
 for i in range(5):
  a=i*2*math.pi/5
  xx,yy=x+r*.81*math.sin(a),y-r*.81*math.cos(a)
  if i==round(z)%5:circle(xx,yy,r*.156,col)
  txt(xx,yy,i,r*.235,BG if i==round(z)%5 else M)
 a=z*2*math.pi/5
 arrow(x,y,x+r*.58*math.sin(a),y-r*.58*math.cos(a),col,9,22)
 orb(x,y,12,col)
def order(t):
 start('Does the order of two moves matter?')
 txt(480,180,'Move up to add your current x to the counter.',37,M)
 f=ease((t-.1)/.22);h=ease((t-.46)/.22)
 for j,(x,col,label) in enumerate([(238,C,'Right, then up'),(722,A,'Up, then right')]):
  txt(x,269,label,43,col)
  u,v=x-127,616
  for i in range(2):
   line(u,v-230*i,u+254,v-230*i,D,4);line(u+i*254,v,u+i*254,v-230,D,4)
   for k in range(2):circle(u+254*i,v-230*k,9,M)
  for i in range(2):txt(u+254*i,669,'x = '+str(i),34,M)
  a,b=(h,f) if j else (f,h)
  px,py=u+254*a,v-230*b
  if f>.05:
   if j:arrow(u,v,u,py,col,9,24)
   else:arrow(u,v,px,v,col,9,24)
  if h>.05:
   if j:arrow(u,py,px,py,col,9,24)
   else:arrow(px,v,px,py,col,9,24)
  orb(px,py,25,col)
  if (a>.96 and j==0) or (b>.96 and j==1):txt(x,336,'Add '+str(1-j),36,col)
  txt(x,745,'Counter  '+str(int(j==0 and h>.95)),47,col)
 line(480,242,480,755)
 if t<.43:end('Both start at zero.\nWhich counter will change?')
 elif t<.69:end('The left path moves up at x = 1.\nThe right path moved up at x = 0.')
 else:end('Same destination. Different counters.\nThe last number remembers the order.')
def product(t):
 start('How can two moves multiply?')
 txt(480,175,'Three steps right. Two steps up.',42,M)
 y=572;u=107
 for i in range(4):
  for j in range(3):circle(u+110*i,y-114*j,8,D)
  txt(u+110*i,633,str(i),36,M)
 f=ease((t-.04)/.21);h=ease((t-.33)/.21);k=ease((t-.61)/.21)
 path([(u,y),(u+330*f,y),(u+330*f,y-114*(h+k))],C,10)
 orb(u+330*f,y-114*(h+k),22,C)
 if h>.1:txt(363,512,'+3',42,A)
 if k>.1:txt(363,400,'+3',42,A)
 txt(263,276,'Position',38,C);txt(707,276,'Counter',38,A)
 dial(707,483,171,A,(h+k)*3)
 txt(480,738,'3 × 2 = 6' if k>.96 else ('3 + 3' if h>.96 else 'x = '+str(round(f*3))),61,W)
 if t<.31:end('Move right to set x to three.')
 elif t<.6:end('Each step up adds three\nto the counter.')
 else:end('The counter wraps at five.\nSix steps leave it on one.',A)
def overview():
 start('How does one change spread?')
 txt(480,180,'Each location holds 125 numbers.',40,M)
 for j,x in enumerate((243,717)):
  glow(x,478,219,C if not j else A,.24)
  circle(x,478,195,None,D,4)
  txt(x,243,'Point '+('A' if not j else 'B'),36,W)
  dots=[]
  for i in range(1,125):
   a=i*2.39996;r=171*math.sqrt(i/125)
   xx=x+math.cos(a)*r;yy=478+math.sin(a)*r
   dots.append((xx,yy))
  if j==0:
   for a in [-.72,.72,2.42,3.86]:
    xx,yy=min(dots,key=lambda p:(p[0]-x-128*math.cos(a))**2+(p[1]-478-128*math.sin(a))**2)
    dots.remove((xx,yy))
    arrow(x,478,xx,yy,C,6,17);orb(xx,yy,15,C)
  for xx,yy in dots:circle(xx,yy,6,shade(D,M,.2))
 arrow(245,478,686,478,A,7,22)
 orb(243,478,28,W);orb(717,478,24,A)
 rect(345,393,615,458,BG,r=18);txt(480,427,'Across space',35,A)
 txt(242,721,'Four linked labels',38,C)
 txt(717,721,'Same label',38,A)
 end('Change one number. It pulls on neighbors\nboth here and at the next point.')
 save('overview')
if __name__=='__main__':
 overview();animate('order',order);animate('product',product)
