from math import log,log2
import json
def measure(row):
    B=row['B'];P=row['P']
    ball=[log(y/x)/log((2*r+.5)/(r+.5)) for x,y,r in zip(B,B[1:],(6,12,24,48))]
    raw=[log2(y/x) for x,y in zip(B,B[1:])]
    heat=[log2(x/y) for x,y in zip(P,P[1:])]
    votes=[]
    for a,b in zip(ball,heat):
        v=round(a)
        votes.append(v if v>0 and abs(a-v)<=.25 and abs(b-v)<=.25 else None)
    yes={a for a,b in zip(votes,votes[1:]) if a is not None and a==b}
    return dict(ball=ball,raw=raw,heat=heat,votes=votes,decision=next(iter(yes)) if len(yes)==1 else None)
if __name__=='__main__':
    print(json.dumps([measure(x) for x in json.load(open('signals.json'))],indent=1))
