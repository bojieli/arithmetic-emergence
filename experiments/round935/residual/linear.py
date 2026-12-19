from pathlib import Path
s=Path('scatter.cpp').read_text().split('void plain')[0]
s+='void evolve'+Path('../../round911/transfer/scatter.cpp').read_text().split('void evolve')[1].split('int main')[0]
s+='int main'+Path('scatter.cpp').read_text().split('int main')[1]
s=s.replace('if(model>=0)translate(Y,U);','').replace('back[i]=C[i]+U[i]+V1[i]','back[i]=model==4?V1[i]:C[i]').replace('if(model>=1){dip(R,A,true);dip(P,V1,false);}', 'if(model==4){dip(R,A,true);dip(P,V1,false);}')
s=s.replace('if(model>=1)source(S,Y,P,B,A,n,model);else plain(S,Y,B,n);','evolve(S,P,A,n,true);').replace('plain(R,Z,back,n);','evolve(R,Z,back,n,false);')
Path('lin.cpp').write_text(s)
s=Path('run.py').read_text().replace("'./scatter'","'./lin'").replace('CubicSpline(ref,t,extrapolate=False)(obs)-t','age(R,Z+(V if code==4 else C)[:,None])')
Path('lin.py').write_text(s)
