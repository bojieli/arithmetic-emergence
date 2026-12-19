from guide import begin,end,text,line,dot,I,R,T,G,study
d=study('round54/late')
begin('Does multiplication still work after the first pulse leaves?',520)
text(40,108,'Correct nonzero products across 16 input pairs and 25 offsets per pair',G,26)
for i,(name,rule) in enumerate([('Original rule','original'),('With five-step jumps','revised'),('Shift disabled after launch','switch'),('Shift disabled throughout','flat')]):
 y=172+i*70
 text(40,y+5,name,I,25,700)
 n,total=d[rule]['nonzero']
 line(400,y-4,980,y-4,'#d4e1e3',24)
 if n:line(400,y-4,400+580*n/total,y-4,T,24)
 else:dot(400,y-4,R,10)
 text(1010,y+5,f'{n} / {total}',T if n else R,25,700)
text(40,458,'The second pulse supplies the second operand one tick after launch.',G,23)
text(40,491,'Zero products are excluded here because a constant zero answer gets them all right.',G,23)
end('late')
