            def corrected(delta):
                def state(a,b):return a+b
                def prod(x,y):return dot(x[:5],y[:5])+dot(x[5:],y[5:])/2
                x=state(*mid)
                momentum=scale(e0/h,state(sub(m,p),sub(z,q)))
                weights=[1/(e[j]*e[j-1]) for j in range(4)]
                A=sum(weights)
                pos=[weights[0]/2+sum(weights[1:i+1]) for i in range(4)]
                def second(g):
                    def energy(r):
                        a=scale(g,add(x,scale(r,momentum)))
                        return n*n*nonlinear(a[:5],a[5:])[0]
                    return (energy(delta)+energy(-delta)-2*energy(D(0)))/delta**2
                def grad(g,active):
                    u=scale(g,x)
                    _,gm,gz=nonlinear(u[:5],u[5:])
                    v=state(L(u[:5],0),L(u[5:],1))
                    return scale(n*n*g,sub(v,state(gm,gz)) if active else v)
                def gradient(active):
                    gs=[grad(g,active) for g in e]
                    total=[sum(vals) for vals in zip(*gs)]
                    return A*prod(total,total)/12-sum((pos[i]-pos[j])*prod(gs[i],gs[j])/2 for i in range(4) for j in range(i))
                Hess=sum((A*A/6-s*(A-s))*second(g)/2 for s,g in zip(pos,e))
                correction=(Hess+gradient(True)-gradient(False))*h*h/4
                return EF+U+correction
            return dict(centered=EF+U,improved=corrected(D('1e-20')),independent=corrected(D('1e-24')))
