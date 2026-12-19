"""Launch only on the authorized cloudml host at GPU 3."""
import gpu
def configs():
    for v in (.4,0.):
        for eps in (.01,0):
            for side in ((1,2,3,5,6,7,8,9) if eps else (1,2,3)):
                yield v,eps,side,20
        for side in (1,3,6):yield v,.01,side,40
if __name__=='__main__':gpu.launch('tangent.txt',configs(),source='tangent.cu')
