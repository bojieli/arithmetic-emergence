def data(path):
    for line in open(path+'.txt'):
        a,b,*w=line.split()
        yield a,b,list(map(float,w))
one={(a,int(b)):w for a,b,w in data('horizon')}
runs={(a,b):w for a,b,w in data('results') if b in ('0','4','formation')}
raw={(a,int(b),int(w[0])):w[1:] for a,b,w in data('raw')}
def show(tag):
    a=one[tag,1]
    x=runs[tag,'0']
    y=runs[tag,'formation']
    long=sum(raw[tag,0,j][-2] for j in range(2))
    fifth=runs.get((tag,'4'),[0,-1])[1]
    print(f'| {tag} | {y[0]:.0f} | {y[2]:.3f} | {x[1]:.0f} | {fifth:.0f} | {a[13]:.0f} | {long:.0f} | {x[3]:.2f} | {x[4]:.2f} | {x[5]:.2f} |')
for tag in ['stand','half','fine','far','seed0','narrow','wide','ell01','ell05','rot','rot0','ref0']+[q+str(i) for q in ['low','random','mix'] for i in [101,102,103]]:
    if (tag,1) in one:show(tag)
