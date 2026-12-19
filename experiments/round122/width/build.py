from pathlib import Path
s=Path('../../round121/edgeprobe/model.cu').read_text()
s=s.replace('int mode,double amp,double re,double im){','int mode,double amp,double re,double im,double width){')
s=s.replace('double r=.04*sqrt(double(radius2(x,y,wrap(w-d))))','double r=(.2/width)*sqrt(double(radius2(x,y,wrap(w-d))))')
s=s.replace('  int center,mode,sign;', '  int center,mode,sign;double width;')
s=s.replace('scanf("%d%d%d",&center,&mode,&sign)!=3','scanf("%d%d%d%lf",&center,&mode,&sign,&width)!=4')
s=s.replace('center,mode,sign*b,br,bi);','center,mode,sign*b,br,bi,width);')
s=s.replace('"trial %d %d %d\\n",center,mode,sign','"trial %d %d %d %g\\n",center,mode,sign,width')
Path('model.cu').write_text(s)
