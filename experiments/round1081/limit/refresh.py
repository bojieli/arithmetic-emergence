from compare import *
p=Path('report.md')
s=p.read_text()
start=s.index('| W | 60 |')
end=s.index('The width response',start)
rows=[]
for label,w,x,u in cases():
    if 'original' not in label:continue
    n,q,k=label.split()
    D=(np.mean(w.W(450))-450)*1e6
    y=u@np.array([[1,1],[0,.046]])
    first=y[450]-D
    second=y[880:]-y[450]-D
    H=y[880:,1];rise=max(H-np.minimum.accumulate(H))
    rows.append(('lmp'.index(q),w.d,f'| {dict(l="W",m="M",p="P")[q]} | {w.d} | {first[0]:.2f} | {second[:,0].mean():.2f} | {first[1]:.2f} | {second[:,1].mean():.2f} | {rise:.2f} |'))
missing=[f'{q} at width {d}' for i,q in enumerate('WMP') for d in [60,120,200] if (i,d) not in [z[:2]for z in rows]]
status='Records pending locally include '+', '.join(missing)+'.\n\n' if missing else 'All nine profile and width cases are present.\n\n'
p.write_text(s[:start]+'\n'.join(v for _,_,v in sorted(rows))+'\n\n'+status+s[end:])
