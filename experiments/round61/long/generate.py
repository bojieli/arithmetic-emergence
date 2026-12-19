from pathlib import Path
s=Path('../../round60/instant/test.cu').read_text()
s=s.replace('182,197,212,227,242,257,272,287,302',','.join(map(str,range(197,543,15))))
for a,b in [('t<=302','t<=542'),('t<302','t<542'),('sizeof(Center)*10','sizeof(Center)*25'),('Center cen[10]','Center cen[25]'),('pos<=9','pos<=24'),('9*n','24*n'),('9ULL*L','24ULL*L'),('9*sizeof(Totals)','24*sizeof(Totals)'),('Totals sums[9]','Totals sums[24]'),('k<9;k++','k<24;k++'),('q[idx]+=.01','q[idx]+=INPUT')]:s=s.replace(a,b)
s=s.replace("hRing(n*9)","hRing(n*24)")
assert '+=INPUT' in s
Path('test.cu').write_text(s)
