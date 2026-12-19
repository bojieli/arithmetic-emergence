"""Article 26–29. Run /tmp/fieldfilm/.venv/bin/python observers.py."""
from kit import *
from math import cos, sin, pi, exp
from csv import DictReader

root = Path(__file__).resolve().parents[3]


def dimensions():
    # Two identically projected square grids, one extruded into a cube.
    start("Why three dimensions instead of two?")
    for x, colour, depth in [(247,C,1),(713,A,0)]:
        txt(x,205,["Sixth power","Fourth power"][depth],42,colour)
        # Axonometric lattice. Each face is subdivided into five unit cells.
        def pt(i,j,k):
            return x+192*(i-j),469+94*(i+j-1)+110*depth-220*k
        glow(x,469,298,colour,.19)
        def face(q,s,t,light):
            def at(a,b):
                return pt(*(q[i]+s[i]*a+t[i]*b for i in range(3)))
            poly([at(0,0),at(1,0),at(1,1),at(0,1)],shade(BG,colour,light))
            for k in range(6):
                for p,r in [(at(k/5,0),at(k/5,1)),(at(0,k/5),at(1,k/5))]:
                    line(*p,*r,shade(BG,colour,.94 if k in (0,5) else light+.35),4 if k in (0,5) else 2)
        X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
        if depth:
            face(X,Y,Z,.13)
            face(Y,X,Z,.22)
        face((0,0,depth),X,Y,.33)
        for i in range(2):
            for j in range(2):
                orb(*pt(i,j,depth),7,colour)
                if depth and i+j:
                    orb(*pt(i,j,0),7,colour)
        txt(x,731,"3D space" if depth else "2D space",51,colour)
    end("The power of the field in the interaction\nchanges which dimension fits the symmetry.")
    save("dimensions")


def memory():
    start("Can a wave remember one bit?")
    for x,b,col in [(265,-1,C),(695,1,A)]:
        # Project a rotating internal polarization onto its two components.
        # The two bit labels are a convention for the two senses of rotation.
        y=329
        glow(x,y,177,col,.35)
        for r in [91,112,133]:
            circle(x,y,r,None,shade(BG,col,.32),2)
        for j in range(144):
            def polar(t,r=112):
                phi=-pi/2-b*(.38+5.14*t)
                return x+r*cos(phi),y+r*sin(phi)
            line(*polar(j/144),*polar((j+1)/144),shade(BG,col,.20+.8*j/144),5+int(j/15))
        arrow(*polar(.965),*polar(1.04),col,11,32)
        txt(x,y-2,str((b+1)//2),99,W)
    txt(480,521,"Could we still read the bit?",38,W)
    p=root/"round1091/memory"
    results=[]
    for folder in ("fine","final"):
        with open(p/folder/"scores.csv") as f:
            for row in DictReader(f):
                if row['floor']=='fixed' and row['window']=='30000' and int(row['d'])>=2:
                    results.append(row)
    for j,dim in enumerate(range(2,6)):
        x=390+j*145
        txt(x,592,f"{dim}D",40,M)
        for i,mode in enumerate(("peak","rms")):
            y=658+74*i
            rows=[r for r in results if int(r['d'])==dim and r['mode']==mode]
            assert sorted(int(r['b']) for r in rows)==[-1,1]
            ok=all(int(r['correct'])>=96 and int(r['opposite'])==0 and int(r['write']) for r in rows)
            assert ok==(dim<4 or (dim==4 and i==1))
            if not j:
                txt(52,y,("Width 70","Matched size")[i],35,W,True,"lm")
            if ok:
                glow(x,y,55,C,.2)
                path([(x-22,y-1),(x-6,y+15),(x+22,y-17)],C,10)
            else:
                line(x-16,y-16,x+16,y+16,R,9)
                line(x-16,y+16,x+16,y-16,R,9)
    end("Both rotations stayed readable in 2D and 3D.\nIn 4D, the starting size mattered.")
    save("memory")


def selection():
    # Illustration only, not a reconstruction of the 125-channel input.
    start("Which snapshot came second?")
    txt(480,201,"Three equally spaced moments, shuffled",36,M)
    for i,t in enumerate((0,2,1)):
        x=184+i*296
        y=436
        col=C if t==1 else M
        rect(x-132,261,x+132,569,"#0b1c33",shade(BG,col,.85 if t==1 else .5),4,21)
        txt(x,308,"ABC"[i],45,col)
        for j in range(-2,3):
            line(x-114,y+32*j,x+114,y+32*j,shade(BG,M,.2),2)
        for j in range(-3,4):
            line(x+32*j,y-80,x+32*j,y+80,shade(BG,M,.2),2)
        mid=x+(t-1)*62
        glow(mid,y-28,71,col,.25)
        def wave(u):
            return y+55-124*exp(-((u-mid)/29)**2)
        pts=[(u,wave(u)) for u in range(x-114,x+115)]
        for j in range(len(pts)-1):
            line(*pts[j],pts[j][0],y+55,shade(BG,col,.26),2)
        path(pts,col,6)
        orb(mid,wave(mid),10,col)
    txt(480,645,"C comes second either way",47,C)
    for x,letters in [(257,"ACB"),(703,"BCA")]:
        for j,ch in enumerate(letters):
            xx=x+(j-1)*125
            txt(xx,724,ch,44,C if j==1 else W)
            if j<2:
                arrow(xx+35,724,xx+90,724,M,4,15)
    txt(480,724,"or",35,M,False)
    end("The middle frame is the same\neven if time runs backward.")
    save("selection")


def observer():
    with open(root/"round1095/selection/joined.csv") as f:
        data=sorted((r for r in DictReader(f) if 8<=int(r['id'])<40),key=lambda r:int(r['id']))
    assert len(data)==32 and all(int(r['O'])==1 for r in data)
    start("What changes when we halve the noise?")
    txt(480,197,"One light per simulated system",37,M)
    for x,title,field in [(237,"Original noise","acc"),(723,"Half the noise","halfNoise")]:
        txt(x,293,title,40,W)
        total=0
        for j,family in enumerate(("balanced","unbiased","slab","cycle")):
            group=[r for r in data if r['family']==family]
            assert len(group)==8
            for k,row in enumerate(group):
                cx=x+49*(k-3.5)
                cy=376+65*j
                if float(row[field])>=.90:
                    total+=1
                    orb(cx,17+cy,17,C)
                else:
                    circle(cx,17+cy,16,shade(BG,M,.10),shade(BG,M,.49),3)
        assert total==(0 if field=="acc" else 13)
        txt(x,694,f"{total} of 32",66,C if total else M)
    end("We could infer the rules in all 32.\nLit systems also passed the bit test.")
    save("observer")


if __name__=="__main__":
    dimensions()
    memory()
    selection()
    observer()
