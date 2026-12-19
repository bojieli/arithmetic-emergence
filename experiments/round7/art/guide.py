from pathlib import Path
import os,json
os.chdir(Path(__file__).parent)
I='#18324a';T='#00756a';R='#ad4829';G='#466076'
def text(x,y,s,col=I,size=26,b=400,anchor='start'):
    v.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{col}" font-weight="{b}" text-anchor="{anchor}">{s}</text>')
def line(x,y,X,Y,c='#c3d4d8',w=2):v.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c,r=8):v.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def begin(title,h):
    global v
    v=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{h}" viewBox="0 0 1200 {h}"><rect width="1200" height="{h}" fill="#f2f6f6"/>']
    text(40,56,title,I,36,700)
def end(n):Path(n+'.svg').write_text(''.join(v)+'</svg>')
def guide(name,title,rows):
    begin(title,111+56*len(rows))
    for j,(l,r) in enumerate(rows):
        y=113+j*56
        line(40,y-37,1160,y-37)
        text(41,y,l,T,25,700);text(355,y,r,I,25)
    end(name)
guide('math','What would count as observing arithmetic?',[
 ('Integer','A count of repetitions of a reversible operation'),
 ('Zero and negatives','Do nothing, or reverse a sequence'),
 ('Addition','Perform two sequences of the same operation in succession'),
 ('Multiplication','Compare the two orders of a pair of repeated operations'),
 ('Modular arithmetic','Identify counts when they return to the same state'),
 ('Divisibility','Measure which changes in stride shorten a return period'),
 ('Prime factor','Find the smallest stride that shortens the current period')])
guide('physical','What would count as observing physics?',[
 ('Time','Recover the order of events and compare recurring clocks'),
 ('Space','Identify persistent locations and their neighbors'),
 ('Distance','Predict when a signal can first arrive'),
 ('Dimension','Measure how the number of reachable locations grows'),
 ('Energy','Find what generates motion and what stays constant'),
 ('Particle','Track a localized disturbance through motion and interaction'),
 ('Gravity','Test whether energy changes a geometry shared by probes')])
begin('When does a change in stride reveal a prime factor?',440)
for j,(n,x) in enumerate(zip([36,18,9,3,1],[120,360,600,840,1080])):
    if j:
        line(x-170,204,x-72,204,T,4)
        text(x-120,157,'÷ '+str(2 if j<3 else 3),R,32,700,'middle')
        v.append(f'<path d="M{x-80},194 l15,10 -15,10Z" fill="{T}"/>')
    dot(x,204,I,57);text(x,218,str(n),'white',40,700,'middle')
text(44,317,'Each circle shows the number of repetitions needed to return to the start.',I,27)
text(44,378,'The four reductions give 36 = 2 × 2 × 3 × 3.',T,30,700)
end('primes')
begin('One wave experiment can miss a change in the instructions',465)
for j,heading in enumerate(['Consistent Y direction','Y reversed only at x = 2']):
    o=55+595*j;text(o,113,heading,I,28,700)
    for x in range(4):
        for y in range(3):
            a=o+54+x*107;b=300-y*65
            if x:line(a-107,b,a,b)
            if y:
                bad=(j and x==2)
                line(a,b,a,b+65,R if bad else T,4)
                v.append(f'<path d="M{a},{b+32} l-8,{(-12 if bad else 12)} h16Z" fill="{R if bad else T}"/>')
            dot(a,b,I,6)
        text(a,338,str(x),G,23,400,'middle')
text(55,391,'View of the horizontal positions. Arrows label the positive Y command.',I,25)
text(55,432,'Reversal preserves all undirected links, so a symmetric wave sees no change.',I,25)
end('reversal')
begin('A graph can reveal which events belong to the same site',458)
for j,(t,n) in enumerate([('Same site',6),('W neighbor',5),('X or Y neighbor',3)]):
    cx=204+j*393;text(cx,119,t,I,27,700,'middle')
    x0=cx-133
    for a in range(n):
        x=cx+(-65+a*32) if n==1 else cx-62+36*a
        for y in (176,307):line(x0,y,x,483-y)
        line(x,176,x,307,T,3)
        for y in (176,307):dot(x,y,T)
    line(x0,176,x0,307,R,6)
    for y in (176,307):dot(x0,y,R,10)
    text(cx,365,str(n)+' four-edge cycles',T,26,700,'middle')
text(40,425,'Each cycle uses the highlighted link and three other links across two event layers.',G,25)
end('events')
begin('What a stronger probe changes',470)
c=json.load(open('../combined/results.json'))
data=sorted([r for r in c if r['R']==64 and r['I']==.07],key=lambda r:r['eps'])
for j,(r,name) in enumerate(zip(data,['Test limit','0.000001','0.00001','0.0001','0.001'])):
    y=151+j*52
    text(40,y,name,I,25,700);text(298,y,f"{r['W']:.4f}",T,26,700)
    if r['centroid']>0:
        x=580+(r['centroid']-49)*32
        line(580,y-9,x,y-9,I,7);dot(x,y-9,I)
        text(x+22,y,f"{r['centroid']:.3f}",I,24)
    else:text(579,y,'No crossing before time 65',R,25,700)
for x,s in [(40,'Coupling weight'),(298,'Wave peak'),(580,'Moving oscillator arrival')]:text(x,98,s,G,24)
text(40,434,'Fixed mesh spacing 1/64. The bars show time beyond 49 in model units.',G,24)
end('stronger')
guide('assessment','How far does the evidence reach?',[
 ('Proved in this algebra','Addition of shifts, multiplication by rectangles, period bounds'),
 ('Recovered in simulation','Site identities, orientations, central periods and travel times'),
 ('Requires added laws','Field propagation, energy transfer and local clock rates'),
 ('Fails as a unique test','One echo cannot identify every instruction or coupling'),
 ('Still open','Why these rules, three spatial dimensions or universal gravity?')])
def data(s):return json.loads(Path('../../round8/'+s+'/results.json').read_text())
begin('Reversing the internal phase reverses the deflection',500)
for x in range(6):
    line(96+160*x,100,96+160*x,393);text(96+160*x,427,f'{x/2:.1f}',G,23,400,'middle')
for y in (-1,0,1):
    line(96,247-y*120,900,247-y*120);text(64,255-y*120,str(y),G,23,400,'middle')
for a in data('magnetic')['runs']:
    r=a[-1]
    if r['n']!=4 or r['sub']!=5 or r['L']!=8 or r['v']!=.4 or r['p']!=256:continue
    color={-1:T,0:I,1:R}[r['k']]
    pts=[(96+s['X']*320,247-s['Y']*120) for s in a]
    for p,q in zip(pts,pts[1:]):line(*p,*q,color,5)
    dot(*pts[-1],color,8)
    text(917,pts[-1][1]+7,'k = '+str(int(r['k'])),color,26,700)
text(40,478,'Intensity center in X and Y, from time 0 to 6. Period 256, grid spacing 1/4.',G,25)
end('packet')
begin('How much energy determines the distant field?',462)
for j,a in enumerate([x for x in data('weight') if x['kappa']==.1 and x['R']==10]):
    y=126+54*j
    text(45,y,f"Weight exponent   {a['alpha']:.1f}",I,24)
    X=625+(a['ratio']-1)*2800
    c=T if j==2 else I
    line(625,y-8,X,y-8,c,8)
    dot(X,y-8,c,9)
    text(955,y,f"{a['ratio']:.2%}",c,26,700)
line(625,82,625,364,T,3)
text(44,407,'Ratio of inferred source strength to total energy. Only the middle law counts',G,25)
text(44,438,'all of the field energy exactly in this static model.',G,25)
end('weight')
begin('Matching the orbit leaves half the bending unexplained',432)
for j,s in enumerate([x for x in data('lensing')['tests'] if x['impact']==1.5 and x['mu']==1e-5]):
    y=159+97*j
    text(39,y,['Clock rates only','Clocks and spatial lengths'][j],I,25,700)
    line(409,y-9,409+24*1e6*s['angle'],y-9,[R,T][j],23)
    text(980,y,f"{s['angle']*1e6:.3f} µrad",I,25,700)
text(40,339,'Both models use the same weak source and agree on the orbit at leading order.',G,25)
text(40,378,'The second includes the spatial response of general relativity at that order.',G,25)
end('lens')
begin('Four signals measure the same 512-edge separation',485)
text(40,99,'Each estimate uses the travel time between two detectors and the same sound speed.',G,25)
x0=357
for n in (0,128,256,384,512,640):
    x=x0+n*1.13
    line(x,140,x,398,I if n==512 else '#c3d4d8',3 if n==512 else 1)
    text(x,432,str(n),I,22,600,'middle')
for j,a in enumerate(json.loads(Path('../../round10/distance/results.json').read_text())[1::2]):
    y=169+67*j
    n=a['inferred_distance']
    text(40,y+8,f"Wave number {a['k0']:.2f}",I,24,600)
    line(x0,y,x0+1.13*n,y,R if j else T,20)
    text(1150,y+8,f'{n:.1f}',I,25,700,'end')
text(357,469,'Inferred distance in edges',G,23)
end('travel')
def study(folder):return json.loads(Path('../../'+folder+'/results.json').read_text())
begin('A ring travels in either direction when circulation reverses',490)
text(40,100,'Position along W, in lattice units. Each line tracks the center of the measured vortex loop.',G,24)
for i in (-12,-6,0,6,12):
    y=270-i*10
    line(110,y,1100,y)
    text(85,y+7,str(i),G,22,400,'end')
for j,row in enumerate(study('round12/mobile')[:2]):
    pts=[(110+49.5*r['time'],270-10*r['weighted_position']) for r in row['trajectory']]
    for a,b in zip(pts,pts[1:]):line(*a,*b,[T,R][j],5)
    for x,y in pts[::8]:dot(x,y,[T,R][j],7)
for t in range(0,21,4):text(110+49.5*t,432,str(t),G,23,400,'middle')
text(600,470,'Elapsed time',I,24,700,'middle')
end('ring')
begin('How much of the predicted clock slowing appears?',460)
text(40,97,'Longitudinal wavelength 16,384 edges. Ranges cover six internal phase patterns.',G,24)
for j in range(6):
    x=405+137*j
    line(x,135,x,367,I if j==5 else '#c3d4d8')
    text(x,404,str(20*j)+'%',G,22,400,'middle')
for j,(b,t) in enumerate([('first','Original field'),(-4,'Second order, b = −4'),(-1,'Second order, b = −1'),(0,'Second order, b = 0')]):
    y=157+63*j
    vals=[x['ratio'] for x in study('round13/scale')['rows'] if x['b']==b and x['wavelength']==16384]
    text(40,y+8,t,I,25,700)
    a=405+685*min(vals);z=405+685*max(vals)
    line(a,y,z,y,T,8)
    for x in vals:dot(405+685*x,y,T,8)
end('slowdown')
begin('Predicting dimension from a noisy echo',445)
text(40,98,'Mean absolute error in dimension from neighborhood growth at radii 8 and 16.',G,25)
d=study('round13/cross')
for j,(s,z) in enumerate([('Prior median',d['constant_mae'])]+[(str(x['T']*8)+' samples',x['mae']) for x in d['performance'] if x['sigma']==.01]):
    y=162+69*j
    text(40,y+7,s,I,26,700)
    line(340,y,340+4000*z,y,G if j==0 else R if j==1 else T,22)
    text(1130,y+7,f'{z:.4f}',I,26,700,'end')
end('forecast')
begin('What follows from the arithmetic, and what do we supply?',568)
for j,(a,b) in enumerate([
 ('Addition','Combine repetitions of the same reversible move.'),
 ('Multiplication','A rectangle records a product, modulo p if the record wraps.'),
 ('Space and distance','Choose which moves count as neighbors and assign costs.'),
 ('Dimension','Count reachable states. The result depends on scale.'),
 ('Time','An update orders events. Duration needs a calibrated clock.'),
 ('Energy','A chosen Hamiltonian generates change and fixes its energy.'),
 ('Relativistic clocks','Some field laws reproduce the rate on selected branches.'),
 ('Gravity','The original field screens a stationary density disturbance.')]):
    y=123+56*j
    line(40,y-37,1160,y-37)
    text(40,y,a,T if j<2 else I,25,700);text(350,y,b,I,23)
end('inputs')
begin('Can two snapshots recover the elapsed time?',475)
text(40,103,'The interval could span 100,000 cycles. Each group uses 4,096 simulated readings.',G,25)
for j,(count,sigma) in enumerate([(2,.01),(3,.01),(4,.01),(4,.03)]):
    r=next(x for x in study('round19/time')['observations'] if x['clocks']==count and x['sigma']==sigma and x['turns']==100000 and x['calibration']==0)
    y=166+j*69
    text(40,y+8,f'{count} clocks, noise {sigma} rad',I,24,700)
    line(373,y,1023,y,'#dae5e5',22);line(373,y,373+650*r['hit_rate'],y,R if j==3 else T,22)
    text(1160,y+7,f"{r['hit_rate']*100:.2f}%",I,24,700,'end')
text(40,450,'A correct reading is within half a cycle of the slowest clock.',G,24)
end('time')
begin('Two clock signals cross and separate in the same field',510)
text(40,100,'Centers of intensity along the collision axis. Color identifies the internal phase pattern.',G,24)
trace=next(x['trace'] for x in study('round19/collision') if x['n']==4 and x['which']==2)
for y in [-12,-6,0,6,12]:
    line(100,270-10*y,1120,270-10*y)
    text(78,276-10*y,str(y),G,22,400,'end')
for j,c in enumerate([T,R]):
    pts=[(100+21*t['t'],270-10*t['x'+str(j)]) for t in trace]
    for a,b in zip(pts,pts[1:]):line(*a,*b,c,5)
    text(440+380*j,485,'Mode '+str(j),c,24,700,'middle')
for i in range(0,49,8):text(100+21*i,432,str(i),G,23,400,'middle')
text(100,485,'Elapsed time',I,23)
end('crossing')
d=study('round20/offaxis')
begin('How strongly do two passing clocks deflect each other?',555)
text(42,101,'Sideways momentum transferred to the zero-turn clock, magnitude in model units',G,25)
for y in range(0,21,5):
    line(102,430-14*y,1110,430-14*y)
    text(80,438-14*y,str(y),G,23,400,'end')
for x in range(0,11,2):text(105+100*x,467,str(x),G,23,400,'middle')
prev=None
for row in d['theory']:
    if row['inverse_spacing']!=32:continue
    point=(105+100*row['offset'],430-14*abs(row['prediction']))
    if prev:line(*prev,*point,R,4)
    prev=point
for row in d['runs']:
    if row['which']==2 and row['h']==.5 and row['offset']>=0:
        dot(105+100*row['offset'],430-14*abs(row['modes'][0]['dpy']),T,10)
dot(88,520,T,10);text(110,528,'Simulation',T,24,700)
line(293,520,343,520,R,4);text(362,528,'Overlap estimate',R,24,700)
text(1112,528,'Initial sideways separation',I,25,700,'end')
end('impulse')
rows=study('round22/twist')
from math import pi,sin,cos
begin('An internal phase can change the lowest frequency on a ring',560)
for j,L in enumerate([12,24]):
    cx=300+600*j
    rec=next(r for r in rows if r['n']==128 and r['r']==1 and r['L']==L)
    text(cx,116,'Circumference '+str(L),I,29,700,'middle')
    for k in range(40):
        a=k*pi/20
        x,y=cx+117*sin(a),271-117*cos(a)
        col=T if j else R
        dot(x,y,'#cad9dc',14)
        t=rec['phase']*k/40
        line(x-9*cos(t),y+9*sin(t),x+9*cos(t),y-9*sin(t),col,3)
        dot(x+9*cos(t),y-9*sin(t),col,3)
    text(cx,266,['Half turn','Full turn'][j],col,28,700,'middle')
    text(cx,301,['π radians','2π radians'][j],G,23,400,'middle')
    text(cx,453,['Squared frequency rises by 0.06854','Shift tends to zero'][j],col,26,700,'middle')
line(600,94,600,470)
text(600,520,'One internal winding. The shift is measured from the minimum on an infinite line.',G,25,400,'middle')
end('twist')
d=study('round23/decode')
begin('Can a returning pulse reveal its internal winding?',620)
text(45,104,'Difference between opposite return phases, in turns on a ring of length 25',G,26)
for i in range(5):
    y=500-i*85
    line(113,y,1120,y)
    text(90,y+7,f'{i/4:g}',G,23,400,'end')
for i in range(12):
    row=next(t for t in d['runs'] if t['n']==16 and t['L']==25 and t['r']==i)
    obs=((row['reference']['phase']-row['raw']['phase'])/(2*pi))%1
    x=121+89*i
    line(x,500-340*i/12,x,500-340*obs,'#99b6bd',4)
    dot(x,500-340*i/12,R,9)
    dot(x,500-340*obs,T,7)
    text(x,537,str(i),G,23,400,'middle')
dot(76,582,T);text(101,591,'Simulated return',T,24,700)
dot(378,582,R);text(400,591,'Continuum prediction',R,24,700)
text(1120,591,'Internal winding',I,25,700,'end')
end('readring')
rows=study('round24/addition')
begin('Do return phases add when the internal windings add?',580)
text(45,106,'Absolute phase error in radians for each pair of windings, sorted within each model',G,25)
from math import log10,remainder,tau
for i,label in enumerate(['1','0.1','0.01','0.001','0.0001','0.00001']):
    line(170,190+55*i,1120,190+55*i)
    text(150,198+55*i,label,G,23,400,'end')
for k,col in [(2,R),(3,T)]:
    z=next(t for t in rows if t['sub']==4 and t['n']==16 and t['L']==35 and t['kind']==k)
    a=[r['matched'] for r in z['samples']]
    errors=sorted(abs(remainder(a[i+j]-a[i]-a[j],tau)) for i in range(1,12) for j in range(i,12-i))
    print(k,min(errors),max(errors))
    for i,e in enumerate(errors):dot(180+32*i,190-55*log10(e),col,7)
dot(170,532,R);text(192,541,'Mixed derivative',R,24,700)
dot(480,532,T);text(502,541,'Integer translation',T,24,700)
text(1125,541,'30 pairs per model',G,23,400,'end')
end('phaseaddition')
d=study('round25/holdout')
begin('When does the detector mistake a double for a sum?',538)
text(42,103,'736 trials per row   •   Amplitude of the higher winding relative to the lower winding',G,24)
for j,row in enumerate(sorted(d,key=lambda r:-r['ratio'])):
    y=160+62*j
    text(50,y+9,('Missing' if not row['ratio'] else f"{row['ratio']:.1f} ×"),I,25,700)
    x=199
    for key,c in [('correct',T),('doubled_first',R),('abstain','#c6d5dc')]:
        n=row[key] or 0
        if n:
            line(x,y,x+n*1.24,y,c,44)
            if n>48:text(x+n*.62,y+8,str(n),I if key=='abstain' else 'white',23,700,'middle')
            x+=n*1.24
    assert abs(x-199-736*1.24)<.01
for x,c,w in [(62,T,'Correct sum'),(390,R,'Double of lower winding'),(868,'#c6d5dc','No detection')]:
    dot(x,485,c,11);text(x+24,494,w,I,24,700)
end('doubles')
d=study('round26/chain')
begin('Does the seven-turn wave need the five-turn intermediate?',554)
text(40,99,'Amplitude of the seven-turn wave after launching one, four and two together',G,24)
for i in range(4):
    y=420-92*i
    line(148,y,1110,y)
    text(128,y+7,f'{i*.002:.3f}',G,22,400,'end')
for k in range(5):
    text(148+240*k,456,str(320*k),G,22,400,'middle')
for idx,col in [(2,T),(3,R),(16,G)]:
    prev=None
    for row in d[idx]['trace']:
        xy=(148+.75*row[0],420-46000*row[2])
        if prev:line(*prev,*xy,col,5)
        prev=xy
    dot(*prev,col,7)
for x,c,w in [(67,T,'Tuned grid'),(327,R,'Five blocked'),(625,G,'Finer grid')]:
    line(x,509,x+44,509,c,5);text(x+56,517,w,c,23,700)
text(1111,517,'Time',I,24,700,'end')
end('mediator')
d=study('round28/budget')
begin('How much energy reaches the six-turn wave?',493)
text(45,105,'Output as a percentage of the initial excess energy in the rotating frame',G,25)
def pos(pct):return 380+(log10(pct)+3)*180
for k in range(-3,2):
    x=pos(10**k)
    line(x,145,x,372)
    text(x,410,f'{10**k:g}%',G,23,400,'middle')
for i,(key,title,col) in enumerate([('full','Both stages tuned',T),('blocked','Four-turn mode blocked',R),('detuned','Wave number up 1%',I)]):
    y=186+i*78
    text(40,y+8,title,I,24,700)
    value=d[key]['F_hess_share']*100;x=pos(value)
    line(380,y,x,y,col,7);dot(x,y,col,11)
    text(x+20,y+8,f'{value:.3g}%',col,23,700)
text(43,464,'Logarithmic scale   •   Quadratic estimate at time 1,280   •   Inputs 1, 3 and 2',G,24)
end('budget')
begin('Reversing the winding reverses the deflection',710)
text(40,100,'All three clocks start at the origin with the same launch speed of 0.4 along X.',G)
traces=study('round33/orbit')
for q in range(3):
    x=112+150*q
    line(x,140,x,660)
    text(x,694,str(q),G,22,400,'middle')
for q in [-1,0,1]:
    y=400-q*150
    line(87,y,523,y)
    text(72,y+7,str(q),G,22,400,'end')
text(48,164,'Y',G,24,700)
text(530,408,'X',G,24,700)
for idx,c,name in [(44,T,'−1 turn'),(36,I,'Zero turns'),(40,R,'+1 turn')]:
    tr=traces[idx]['trace']
    assert tr[-1]['r']=={44:-1,36:0,40:1}[idx] and tr[-1]['m']==8
    pts=[(112+150*u['X'],400-150*u['Y']) for u in tr]
    for a,b in zip(pts,pts[1:]):line(*a,*b,c,4)
    for pt in pts[2::2]:dot(*pt,c,6)
    x,y=pts[-1]
    text(x+18,y-14 if idx==36 else y+7,name,c,23,700)
dot(112,400,I)
text(670,210,'Where is the clock after six time units?',I,25,700)
for j,(idx,c) in enumerate([(44,T),(36,I),(40,R)]):
    z=traces[idx]['trace'][-1]
    text(672,278+64*j,'Winding %+.0f'%z['r'] if idx!=36 else 'Winding 0',c,26,700)
    text(884,278+64*j,'(%.3f, %+.3f)'%(z['X'],round(z['Y'],3)+0.),c,26)
text(670,510,'Each dot marks one time unit.',G)
text(670,558,'The curves follow the center of charge',G)
text(670,595,'in the plane of the arithmetic loop.',G)
end('magnetic')
