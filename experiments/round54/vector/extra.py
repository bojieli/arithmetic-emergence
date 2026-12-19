from gpu import launch,cell,root
def configs():
    for dual in (0,1):
        for d in (5,10):
            for axis in ((0,3,4) if d==5 else (0,3)):
                yield dual,axis,1,180,d,45,*cell()
if __name__=='__main__':
    source=(root/'wave.cu').read_text()
    source=source.replace('axis==3?1/sqrt(3.):axis==j','axis==3?1/sqrt(3.):axis==4?(j<2?1/sqrt(2.):0.):axis==j')
    source=source.replace('m.axis==3||m.axis==j','m.axis==3||(m.axis==4&&j<2)||m.axis==j')
    source=source.replace('m.axis==3?sqrt(3.):1.', 'm.axis==3?sqrt(3.):m.axis==4?sqrt(2.):1.')
    source=source.replace('(axis==3?sqrt(3.):1.)','(axis==3?sqrt(3.):axis==4?sqrt(2.):1.)')
    launch('extra.txt', configs(),source)
