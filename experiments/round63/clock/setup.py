from pathlib import Path
x=Path('source.cu').read_text()
x=x.replace('if(t==0){','if(t==0&&!early){')
x=x.replace('for(int R:{4,5,6,8,10}){','for(int jphase=0;jphase<5;jphase++){\n int R=jphase==4?6:8;double angle=(jphase%4)*TAU/8;')
x=x.replace('centers+age,R,0,0,0','centers+age,R,0,angle,0')
x=x.replace('for(int l=0;l<4;l++)','for(int l=(jphase?2:0);l<4;l++)')
x=x.replace('printf("%d ",R);','printf("%d %d ",R,l<2?-1:(jphase%4)+4*(l-2));')
Path('clock.cu').write_text(x)
