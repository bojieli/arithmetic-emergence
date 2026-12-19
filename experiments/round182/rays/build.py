from pathlib import Path
s=Path('../../round150/universality/transit/model.cu').read_text()
s=s.replace('int offset,int mode','int width,int mode').replace('wrap(w+offset))/15.','wrap(w+100))/(width*5.)')
s=s.replace('double*acc,int pos){','''double*acc){
 int idx=blockIdx.x;
 int offsets[7]={8,14,18,20,22,26,32};
 int pos=offsets[idx/70]*5;
 int b=(idx%35-17)*10;
 int axis=(idx/35)%2;''').replace('spatial(x,y,pos)','spatial(x+(axis?0:b),y+(axis?b:0),pos)').replace('*acc=a','acc[idx]=a')
s=s.replace('alloc(301)','alloc(301*490)').replace('host(301)','host(301*490)').replace('center=distance*5/2','center=distance').replace('record<<<1,BS>>>(q,output+k,center)','record<<<490,BS>>>(q,output+k*490)')
Path('model.cu').write_text(s)
