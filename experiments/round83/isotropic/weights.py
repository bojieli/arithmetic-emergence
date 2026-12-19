from fractions import Fraction as F
for index in (0,1,2,4):
    q=F(10004,10000)/(12+F(8,75))*F(index,2)
    a=1-37*q/9
    w=F(1,4)+25*q/9
    assert 12*(a+w)+16*q==15
    assert a+w/25+4*q==F(101,100)
    assert (a+w/625+4*q)/12-q==F(10004,120000)*(1-F(index,2))
    assert min(a,w)>0 and q>=0
    print(index,float(a),float(w),float(q))
