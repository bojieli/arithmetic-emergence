from pathlib import Path
source=Path("orient.py").read_text().split("if __name__")[0]
p=Path("parity.py").read_text().split('for eta in')[0].replace('from orient import *','').replace("    print('eta',eta,'neutral exponents',np.round(np.linalg.eigvals(f[np.ix_(neutral,neutral)]),5),'coupling',np.max(abs(f[neutral][:,[0,1,2,3,6,7,8,9]])))","    return max(np.linalg.eigvals(f[np.ix_(neutral,neutral)]).real)")
for W in [.395,.398,.4,.403,.404,.405,.406,.407,.408,.409,.41,.413,.4156269378,.418,.42,.425,.43,.45]:
    exec(source.replace("M-4*mu*","M-4*W**2*")+p)
    print('%.5f'%W,*['%.4g/%.4g'%(max(response(eta,1)[1].real),block(eta)) for eta in [0,.1,.5,1]])
