from plot import *
d=json.loads(Path('results.json').read_text())['summary']
corrected=json.loads(Path('diagnostics.json').read_text())['cases']
fin=json.loads(Path('finite_results.json').read_text())
def bar(x,y,w,h,color):
    if w<0:x+=w;w=-w
    a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" rx="3"/>')
def scale(v):return 1e6*v
text(76,82,'Wave phases control transfer from short to long waves',ink,45,700)
text(76,144,'The power in each input is fixed. Sixteen pairs of waves can all drive the same initially empty mode.',mid,26)
text(76,228,'Energy in the long wave after 32,768 periods',ink,30,700)
text(76,270,'Parts per million of the initial free energy',mid,23)
for k in range(7):
    x=430+k*155
    line(x,301,x,505)
    text(x,541,10*k,mid,23,400,'middle')
for j,(case,group,label,col) in enumerate([('0','a','Aligned phases',teal),('0','c','Random phases',blue),('1','a','Aligned and detuned',violet)]):
    x=d[case][group]
    val=scale(x['q']);y=338+65*j
    text(76,y+7,label,col,25,700)
    bar(430,y-16,15.5*val,32,col)
    text(455+15.5*val,y+8,f'{val:.3g}',ink,24,700)
    u=430+15.5*scale(x['pred'])
    line(u,y-23,u,y+23,ink,3)
text(76,604,'Dark marks show predictions. Detuning shifts the input frequencies while preserving total free energy.',mid,24)
text(76,695,'Where did the energy go in the aligned case?',ink,30,700)
x=d['0']['a']
for j,(name,title,col) in enumerate([('lower','Lower tones',teal),('upper','Upper tones',warm),('otherhigh','Other short waves',violet),('high','Net short waves',blue),('q','Long wave',teal)]):
    left=76+285*j
    text(left,766,title,col,25,700)
    text(left,822,f"{scale(x[name]):+,.3f}",ink,32,700)
line(76,865,1456,865)
value=corrected['0']['a']['measured']
text(76,926,f"Uniform motion gained {scale(x['mean']):.2f} parts per million. The corrected interaction term changed by {scale(value['adjusted']-value['total']+x['potential']):+.2f}.",mid,24)
text(76,989,f"The remaining imbalance is {100*abs(value['adjusted_imbalance']):.3g}% of the energy gained by the long wave.",ink,29,700)
text(76,1041,'Driven diagonal ring, n = 32. The correction uses the common long-wave coefficient from the four-tick cycle.',mid,23)
save('transfer')
