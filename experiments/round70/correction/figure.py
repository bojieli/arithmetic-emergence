from run import *
def main():
 results=json.loads(Path('results.json').read_text())
 assert len(results['pairs'])==2 and all(q['valid'] for q in results['pairs'])
 cases=rows(Path('cases.txt'))
 z=['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="690" viewBox="0 0 1220 690"><rect width="1220" height="690" fill="#fcfbf5"/>']
 def text(x,y,s,size=18,w=400,anchor='start',fill='#183340'):
  z.append(f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{fill}">{s}</text>')
 def line(x,y,a,b,c,t=1):
  z.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{t}"/>')
 text(38,49,'Can initial energy and velocity determine a clock rate?',36,700)
 text(38,88,'Each pair has the same measured energy and velocity to eight significant digits. The launch widths differ.',21)
 text(38,132,'Minimum unavoidable local rate error for a shared prediction',23,600)
 teal='#00746f';orange='#b84d1d'
 for u,(label,c) in enumerate([('Carrier',teal),('Internal tag',orange)]):
  x=784+163*u;line(x,125,x+25,125,c,4);text(x+36,132,label,20)
 plots=[]
 for j,p in enumerate(results['pairs']):
  i=p['first']
  a,_=raw(cases[i]);b,_=raw(cases[i+4])
  curves=[]
  for col in (4,6):
   vals=[]
   for k in [1,2,5,6]:
    s,t=[cumulative(signal(o[k],col)) for o in (a,b)]
    vals.append([100*abs(x-y)/(slope(s)+slope(t)) for x,y in zip(windows(s),windows(t))])
   curves.append([max(x) for x in zip(*vals)])
  plots.append(curves)
 high=math.ceil(10*max(max(x) for c in plots for x in c))/10
 for j,(p,c) in enumerate(zip(results['pairs'],plots)):
  x0=93+j*585
  E,V=cases[p['first']][6:8]
  text(x0,181,f'Pair {j+1}     E = {E:.8g}     V = {V:.8g}',20,600)
  def y(v):return 495-280*v/high
  for i in range(round(high*10)+1):
   t=i/10
   text(x0-12,y(t)+6,f'{t:.1f}%',16,400,'end')
   line(x0,y(t),x0+485,y(t),'#27373a' if i==1 else '#d0dad5',2 if i==1 else 1)
  for t in [10,30,50,70,90,110]:text(x0+4.85*(t-10),523,t,17,400,'middle')
  for values,color in zip(c,[teal,orange]):
   pts=' '.join(f'{x0+485*i/500:.3f},{y(v):.3f}' for i,v in enumerate(values))
   z.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" points="{pts}"/>')
  text(x0+243,554,'Center of each 20-unit window after writing',17,400,'middle')
 text(38,600,'The black line marks the 0.1% target. Above it, any single forecast fails on at least one member of a pair.',20)
 text(38,637,'The bound uses the rate difference divided by the sum of full mean rates. Each point takes the largest bound',18)
 text(38,663,'over four identical written-angle comparisons. The result concerns these two observables and this clock readout.',18)
 Path('pairs.svg').write_text('\n'.join(z+['</svg>'])+'\n')
if __name__=='__main__':main()
