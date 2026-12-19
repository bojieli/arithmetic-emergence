import csv
rows=list(csv.DictReader(open('prediction.csv')))
d={r.split()[0]:float(r.split()[9]) for r in open('results.log') if r.startswith('random665')}
assert len(d)==16
with open('orientation.svg','w') as f:
 def put(a):print(a,file=f)
 def label(x,y,v,size=14,color='#20324a',anchor='middle'):
  put(f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial,sans-serif" font-size="{size}" text-anchor="{anchor}">{v}</text>')
 put('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 434"><rect width="850" height="434" fill="#f8fbff"/>')
 label(35,36,'Which rotating clouds retain their central energy?',24,anchor='start')
 label(35,64,'16 fresh orientations   /   fixed noise and energy   /   ten million time units',15,anchor='start')
 for a,key,title,rho in [(76,'rank_quartic','Effective quartic',.897),(482,'rank_bare','Bare quartic',-.112)]:
  label(a+152,105,title+'    ρ = '+str(rho),17)
  for y in range(70,91,5):
   yy=350-(y-70)*11
   put(f'<path d="M {a} {yy} h300" stroke="#d8e0e9"/>')
   label(a-7,yy+5,str(y)+'%',13,anchor='end')
  for x in (1,4,8,12,16): label(a+(x-1)*20,370,x)
  for r in rows:
   x=a+(float(r[key])-1)*20;y=350-(100*d[r['case']]-70)*11
   c='#008071' if float(r['rank_quartic'])<=4 else '#405375'
   put(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"><title>{r["case"]} {d[r["case"]]:.2%}</title></circle>')
  label(a+150,393,'Predicted rank  (1 = highest retention)')
 label(425,421,'Vertical axis shows retained E100 after formation. Teal marks the four highest effective-quartic predictions.',13)
 put('</svg>')
