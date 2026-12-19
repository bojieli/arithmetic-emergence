import math
M2=math.sqrt((5-math.sqrt(5))/16)
runs=[("j38",0.394592,220.0),("j44",0.385336,770.0)]
print("model:  period = pi / |2w - m1 - m2|,  m2 = sqrt((5-sqrt5)/16) = %.6f (exact)\n" % M2)
print("solve each run for m1 independently:")
sols=[]
for lab,w,P in runs:
    gap=math.pi/P                      # |2w - m1 - m2|
    a=2*w-M2-gap; b=2*w-M2+gap         # two roots
    sols.append((lab,w,P,a,b))
    print("   %-4s w=%.6f  period=%.0f  ->  m1 = %.6f  or  %.6f" % (lab,w,P,a,b))
print()
best=None
for ra in sols[0][3:]:
    for rb in sols[1][3:]:
        d=abs(ra-rb)
        if best is None or d<best[0]: best=(d,ra,rb)
d,ra,rb=best
m1=(ra+rb)/2
print("closest pair:  %.6f  vs  %.6f   -> agree to %.4f%%" % (ra,rb,100*d/m1))
print("   m1 = %.6f +- %.6f  (from two independent objects, nothing fitted jointly)" % (m1,d/2))
print()
print("check: does that m1 reproduce both periods?")
for lab,w,P in runs:
    pred=abs(math.pi/(2*w-m1-M2))
    print("   %-4s predicted %.0f   measured %.0f   (%.1f%%)" % (lab,pred,P,100*abs(pred-P)/P))
print()
print("closed-form search for m1^2 = %.8f :" % (m1*m1))
s5=math.sqrt(5)
cands=[]
for num,nl in ((5-s5,"5-v5"),(5+s5,"5+v5"),(3-s5,"3-v5"),(7-s5,"7-v5"),(15-s5,"15-v5"),
               (10-2*s5,"10-2v5"),(1,"1"),(2,"2"),(3,"3"),(5,"5"),(s5,"v5"),(2*s5,"2v5")):
    for den,dl in ((2,"2"),(4,"4"),(8,"8"),(16,"16"),(20,"20"),(32,"32"),(5,"5"),(10,"10")):
        v=num/den
        if v>0 and abs(v-m1*m1)/(m1*m1)<0.004: cands.append(("(%s)/%s"%(nl,dl),v))
for lab,v in cands: print("   %-12s = %.8f   (%.3f%% off)" % (lab,v,100*abs(v-m1*m1)/(m1*m1)))
if not cands: print("   no simple sqrt-5 form within 0.4%")
print()
print("threshold: period diverges at 2w = m1+m2, i.e. w = %.6f" % ((m1+M2)/2))
