from pathlib import Path
s=Path('analyze.py').read_text()
s=s.replace("u,b,v,z=load('large' if kind=='large' else f'b{d}',d)","u,b,v,z,extra=load('clarge' if kind=='large' else f'c{d}',d)\n assert [u,b,v,z]==load('large' if kind=='large' else f'b{d}',d)")
s=s.replace('total=[x+y for x,y in zip(direct,medium)]','''saturation=[gamma**2*extra[k] for k in ids]
 combined=[x+y for x,y in zip(medium,saturation)]
 total=[x+y for x,y in zip(direct,combined)]''')
s=s.replace('direct=score(direct)','saturation=score(saturation),combined=score(combined),direct=score(direct)').replace('if d<=4','if d<=8')
s=s.replace('abs(shift(medium)))','abs(shift(medium))+abs(shift(saturation)))')
s=s.replace("'direct','medium','total','exact'","'direct','medium','saturation','combined','total','exact'").replace("'medium','direct','total'","'medium','saturation','combined','direct','total'")
s=s.replace("'summary.json'","'corrected.json'")
Path('score.py').write_text(s)
