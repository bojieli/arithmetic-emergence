from pathlib import Path
s=Path('analyze.py').read_text().split('def comparison(')[0]
s=s.replace('def study(key):','''def study(key):
 r=int(key[1]);K0=.20890894205034952;K=K0/r**2
 c=sqrt(.04*(K+25*(1+K0-K)))''').replace('len(cols)==91','len(cols)==133').replace('offset=1+30*i','offset=1+44*i')
s=s.replace('z,j=cols[offset+2+b:offset+4+b]','z,j,v=cols[offset+2+3*b//2:offset+5+3*b//2]')
s=s.replace("for law,a,d in [('feedback',1,0),('saturation',0,1),('base',1,1),('tanh',1,2/3)]:","for law,a,d,f in [('feedback',1,0,0),('saturation',0,1,0),('direct',0,0,1),('base',1,1,1)]:")
s=s.replace('a*r+d*s) for r,s in zip(z,j)','a*r+d*s+f*l) for r,s,l in zip(z,j,v)').replace("('tanh','delay')","('direct','delay')")
s+="""
if __name__=='__main__':
 data={p:study(p) for r in (1,2,3) for p in (f'r{r}-.2',f'r{r}-.1')}
 Path('prediction.json').write_text(json.dumps(data,indent=1))
"""
Path('predict.py').write_text(s)
