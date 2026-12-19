from pathlib import Path
s=Path('wide.cu').read_text().replace('int main(',Path('energy.cu').read_text()+'\nint main(')
s=s.replace('logs*6*8','logs*10*8').replace('stats+6*(i/stride)','stats+10*(i/stride)').replace('fwrite(b,8,logs*6','fwrite(b,8,logs*10').replace('    if(i==N)break;', '')
s=s.replace('    step<<<','''    if(i%stride==0)energy<<<(R*Z+127)/128,128>>>(x,v,h,R,Z,stats+10*(i/stride)+6,i?dt/2:0,i?imp/dt:0);
    if(i==N)break;
    step<<<''')
Path('ec.cu').write_text(s)
s=Path('calrun.py').read_text().replace("'./wide'","'./ec'").replace('m=6*','m=10*').replace('reshape(-1,6)','reshape(-1,10)').replace('name,mom=mom,','name,mom=mom,e150=mom[:,7]/mom[:,6],e100=mom[:,9]/mom[:,8],')
s=s.replace("['cal','wide']","['ec']").replace('run(w,D,v,h,dt,L,720','run(w,D,v,h,dt,L,D+240 if v else 720').replace('[.02,.04]','[.02]').replace('[120,0,480,240]','[120,0,480]')
s=s.replace('D+240 if v else 720','720')
Path('ec.py').write_text(s)
s=Path('read.py').read_text().replace("['peak','cent','track'] if", "['e150','e100','track','peak','cent'] if 'e150' in d else ['peak','cent','track'] if")
Path('ecread.py').write_text(s)
