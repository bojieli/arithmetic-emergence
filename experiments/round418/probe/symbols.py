"""Exact lattice symbols of the R372 canonical rule on the cell-uniform (long-wave) branch, and the
pre-registered correction factors of round418/probe/protocol.md.  Pure python, no numpy.

    G_h(k) = sum_a [64(1-cos 5 k_a) - 4(1-cos 10 k_a)]/600          (fifth-step gradient, -> k^2)
    M_h(k) = (6 - sum_l w_l sum_a 2 cos(l k_a)/78125)/8             (seven-term mass operator, -> 23.10 k^8)

Usage: python3 symbols.py            -> table to stdout
       python3 symbols.py k          -> one line of machine-readable values for that k
"""
import math, sys

W = [73920, 13860, -9240, -2464, 2016, 264, -231]
L = [1, 4, 6, 9, 11, 14, 16]


def Gh(k):
    return sum((64 * (1 - math.cos(5 * a)) - 4 * (1 - math.cos(10 * a))) / 600 for a in k)


def Mh(k):
    return (6 - sum(wl * sum(2 * math.cos(ll * a) for a in k) for wl, ll in zip(W, L)) / 78125) / 8


def om(k):
    return math.sqrt(Gh(k) + Mh(k))


def axis(kk):
    """Everything needed for a wave travelling along one axis with wavenumber kk."""
    k = [0.0, 0.0, kk]
    g, m = Gh(k), Mh(k)
    o = math.sqrt(g + m)
    bp = m / (g + m)                      # article section 26 beta
    e = 1e-6
    vg = (om([0, 0, kk + e]) - om([0, 0, kk - e])) / (2 * e)
    vph = o / kk
    # transverse group-direction factor: theta_group = theta_k * (dw/dk_z)^-1 ... = vph/vg_z at fixed |k|
    # d omega/d k_x at k_x=0 is k_x/omega, so v_gx = k_x/omega; v_gz = vg.
    # theta_group = v_gx/v_gz = (k_x/omega)/vg = theta_k * (kk/omega)/vg = theta_k /(vph*vg)
    tg = 1.0 / (vph * vg)
    # deflection of the wavevector:  theta_k = -(vph/vg)(2-beta') * int dPhi/dx dz
    fk = (vph / vg) * (2 - bp)
    fg = fk * tg
    # group delay:  lag = (2-beta')/vg * int (-Phi) dz ... per unit of int(-Phi)dz
    fl = (2 - bp) / vg
    return dict(k=kk, Gh=g, Mh=m, omega=o, vph=vph, vg=vg, beta=bp, f_theta_k=fk, f_theta_g=fg, f_lag=fl)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        d = axis(float(sys.argv[1]))
        print(' '.join('%s=%.12g' % (a, b) for a, b in d.items()))
    else:
        print('# exact lattice symbols, h = 1, k along one axis')
        print('# %-6s %-14s %-13s %-13s %-12s %-12s %-12s %-12s %-12s' %
              ('k', 'G_h/k^2', 'M_h/k^8', "beta'", 'v_ph', 'v_g', 'f_theta_k', 'f_theta_g', 'f_lag'))
        for kk in [0.025, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]:
            d = axis(kk)
            print('  %-6.4g %-14.10g %-13.6g %-13.6g %-12.9g %-12.9g %-12.9g %-12.9g %-12.9g' %
                  (kk, d['Gh'] / kk ** 2, d['Mh'] / kk ** 8, d['beta'], d['vph'], d['vg'],
                   d['f_theta_k'], d['f_theta_g'], d['f_lag']))
        print()
        print('# uniform Phi response of the long-wave branch:  v/v_0 = sqrt((1+4 Phi)(1 - 2 Phi beta"))')
        for P in [-0.01, -0.005, 0.01]:
            for kk in [0.1, 0.2, 0.4]:
                b = axis(kk)['beta']
                print('  Phi=%-8g k=%-5g v/v0=%.10g' % (P, kk, math.sqrt((1 + 4 * P) * (1 - 2 * P * b))))
        print()
        print('# uniform Phi, k=0 clock ratio for a massive species: sqrt((1+4 Phi)(1-2 Phi))')
        for P in [-0.01, -0.005, 0.01]:
            print('  Phi=%-8g ratio=%.10g  kinetic-only=%.10g  mass-only=%.10g' %
                  (P, math.sqrt((1 + 4 * P) * (1 - 2 * P)), math.sqrt(1 + 4 * P), math.sqrt(1 - 2 * P)))
