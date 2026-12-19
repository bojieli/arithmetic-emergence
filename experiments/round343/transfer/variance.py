from theory import *
for start in (128,1920):
    c=[unit(k,32768) for k in tones(start)]
    def dot(x,y):return sum(a.conjugate()*b for a,b in zip(x,y))
    mu=sum(dot(x,x).real for x in c)
    var=sum(abs(dot(x,y))**2 for j,x in enumerate(c) for k,y in enumerate(c) if j!=k)
    total=[sum(v) for v in zip(*c)]
    print(start, 'expected gain',dot(total,total).real/mu,'random mean relative SE',math.sqrt(var/80)/mu)
