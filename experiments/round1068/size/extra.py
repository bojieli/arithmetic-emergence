from pathlib import Path
src=Path('wave.cpp').read_text()
k=Path('../../round951/reunion/l5.cpp').read_text()
k=k[k.index('constexpr int ell'):k.index('double plane3(')]
k='\n'.join(line if 'const double x[]' in line else line.replace('120.','width').replace('120','width').replace('180','lower').replace('300','upper') for line in k.splitlines())
k=k.replace('step9','step13').replace('double three','double five')
s=src.replace('int main(',k+'\ndouble plane5(double t,double r){return five(t,r)-2*five(t-210,r)+five(t-420,r);}\nint main(')
s=s.replace('Row F,P,Y,J;', 'Row F,P,Y,J,K;V q5(N*L),m5(N*L),i5(L);')
s=s.replace('&F,&P,&J','&F,&P,&J,&K').replace('i3[i]=plane3(n*dt,i*h);','i3[i]=plane3(n*dt,i*h);i5[i]=plane5(n*dt,i*h);')
s=s.replace('q3[j]=(1+x)*p3;', 'q3[j]=(1+x)*p3;double p5=K.f[j]+i5[i];q5[j]=(1+x)*p5;').replace('p3*p3/14.;','p3*p3/14.+pow(r,10)*p5*p5/22.;')
s=s.replace('graph(q3,m3);','graph(q3,m3);graph(q5,m5);').replace('q3[j]=.5*p3*m[j]+x*m3[j];','q3[j]=.5*p3*m[j]+x*m3[j];double p5=K.f[j]+i5[i];q5[j]=.5*p5*m[j]+x*m5[j];').replace('p3*m3[j]/7.;','p3*m3[j]/7.+pow(r,10)*p5*m5[j]/11.;').replace('step9(J,q3,n);','step9(J,q3,n);step13(K,q5,n);')
Path('extra.cpp').write_text(s)
r=Path('pipeline.py').read_text().replace('exec(src)',"exec(src.replace('./wave','./extra'))").replace('A,B,J=', 'A,B,J,K=',1).replace('T+1,3,65','T+1,4,65').replace('mode(J)*r[:nr,None]**2','mode(J)*r[:nr,None]**2+mode(K)*r[:nr,None]**4').replace('predict(tag,width','predict(tag+"5",width')
Path('check.py').write_text(r.replace(".split('A,B,J,K=')",".split('A,B,J=')").replace('A,B,J=z','A,B,J,K=z'))
