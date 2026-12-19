"""Driver for probe<r>.cu / refprobe<r>.cu: prepared R372/R382 packets of species r falling towards, and ticking
next to, a prescribed helicity-2 source.   python3 launch_probe.py <stage> <species>

Fixed packet preparation, identical to the R386/R392 accepted launches: R=20, Tmax=420, period=1, bc=1 (absorbing
shell), lin=0, amp=1.2, seed=amp^2, damp=0.5, width=25, K=0 (at rest), ratio=1.
Trailing Phi arguments: A, D (source offset along +w, sites), rc=24, unif, pmode, env.
"""
import json, os, subprocess as sp, sys, time
from pathlib import Path

OUT = Path('out'); OUT.mkdir(exist_ok=True)
BASE = dict(R=20, dt=0.25, Tmax=420, period=1, bc=1, lin=0, amp=1.2, damp=0.5, width=25, K=0, ratio=1, rc=24)


def run(exe, name, N, A, D, pmode=0, dt=0.25, unif=0.0, scale=1.0, pfix=0):
    a = [N, BASE['R'], dt, BASE['Tmax'], BASE['period'], BASE['bc'], BASE['lin'], BASE['amp'],
         BASE['amp'] ** 2, BASE['damp'], BASE['width'], 0, BASE['K'], BASE['ratio'],
         A * scale, D * scale, BASE['rc'] * scale, unif, pmode, 0, pfix]
    f = OUT / (name + '.dat')
    if f.exists() and (OUT / (name + '.json')).exists():
        print('skip', name, flush=True); return
    t0 = time.time()
    with open(str(f) + '.tmp', 'w') as o, open(str(OUT / (name + '.err')), 'w') as e:
        sp.run([exe, *map(str, a)], stdout=o, stderr=e, check=True)
    os.rename(str(f) + '.tmp', str(f))
    (OUT / (name + '.json')).write_text(json.dumps(dict(
        args=a, name=name, exe=exe, N=N, A=A, D=D, pmode=pmode, dt=dt, unif=unif, scale=scale, pfix=pfix,
        secs=time.time() - t0)))
    print('done', name, '%.1f s' % (time.time() - t0), flush=True)


def nm(tag, s, N, A, D, pmode, dt):
    return 'p%s_s%d_n%d_A%d_D%d_pm%d_dt%d' % (tag, s, N, round(10 * A), D, pmode, round(1000 * dt))


def stage_main(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0), (2.0, 160, 0), (1.0, 100, 0), (1.0, 220, 0),
                          (1.0, 160, 1), (1.0, 160, 2)]:
        run(e, nm('', s, 540, A, D, pmode, 0.25), 540, A, D, pmode)


def stage_dt(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0)]:
        run(e, nm('', s, 540, A, D, pmode, 0.125), 540, A, D, pmode, dt=0.125)


def stage_box(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0)]:
        run(e, nm('', s, 660, A, D, pmode, 0.25), 660, A, D, pmode)


def stage_h(s):
    """matched physical geometry on a fixed physical box 540, spacing h = 540/N"""
    e = './refprobe%d' % s
    for N in [540, 660]:
        for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0)]:
            run(e, nm('h', s, N, A, D, pmode, 0.25), N, A, D, pmode, scale=N / 540.)


def stage_extra(s):
    """more D values for the 1/D redshift fit, and a stronger source for linearity"""
    e = './probe%d' % s
    for (A, D, pmode) in [(1.0, 130, 0), (1.0, 190, 0), (0.5, 160, 0), (2.0, 100, 0),
                          (2.0, 160, 1), (2.0, 160, 2)]:
        run(e, nm('', s, 540, A, D, pmode, 0.25), 540, A, D, pmode)


def stage_weak(s):
    """weak-field extrapolation of tests 0 and 2: the measured coefficients drift linearly with Phi = -A/D"""
    e = './probe%d' % s
    for (A, D, pmode) in [(0.25, 160, 0), (0.5, 160, 0), (0.25, 220, 0), (0.5, 220, 0),
                          (0.5, 100, 0), (0.5, 160, 1), (0.5, 160, 2), (0.25, 160, 1), (0.25, 160, 2)]:
        run(e, nm('', s, 540, A, D, pmode, 0.25), 540, A, D, pmode)


def stage_dscan(s):
    e = './probe%d' % s
    for D in [120, 140, 180, 200, 240]:
        run(e, nm('', s, 540, 1.0, D, 0, 0.25), 540, 1.0, D, 0)


def stage_pm(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(1.0, 100, 1), (1.0, 100, 2), (1.0, 220, 1), (1.0, 220, 2),
                          (2.0, 160, 1), (2.0, 160, 2)]:
        run(e, nm('', s, 540, A, D, pmode, 0.25), 540, A, D, pmode)


def stage_h3(s):
    """third and fourth spacings on the fixed physical box 540"""
    e = './refprobe%d' % s
    for N in [440, 600]:
        for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0)]:
            run(e, nm('h', s, N, A, D, pmode, 0.25), N, A, D, pmode, scale=N / 540.)
    for N in [540, 660]:
        for (A, D, pmode) in [(1.0, 160, 1), (1.0, 160, 2)]:
            run(e, nm('h', s, N, A, D, pmode, 0.25), N, A, D, pmode, scale=N / 540.)


def stage_dt3(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0), (1.0, 160, 1), (1.0, 160, 2)]:
        run(e, nm('', s, 540, A, D, pmode, 0.0625), 540, A, D, pmode, dt=0.0625)


def stage_box2(s):
    e = './probe%d' % s
    for (A, D, pmode) in [(0.0, 160, 0), (1.0, 160, 0), (1.0, 160, 1), (1.0, 160, 2)]:
        run(e, nm('', s, 660, A, D, pmode, 0.25), 660, A, D, pmode)


def stage_unif(s):
    """decisive clock test: a BOUND packet in a strictly uniform Phi.  No gradient, no fall, no change of
    position, so the only thing measured is the internal oscillation rate.  The exact predictions are the
    V2 gate values -- sqrt((1+4Phi)(1-2Phi)), sqrt(1-2Phi), sqrt(1+4Phi) for pmode 0, 1, 2 -- which a
    k = 0 plane wave of the same species already reproduces to 1e-4."""
    e = './probe%d' % s
    run(e, 'u_s%d_n540_U0_pm0_dt250' % s, 540, 0.0, 160.0, 0, unif=0.0)
    for u in [-0.01, -0.0063, -0.0025]:
        for pmode in [0, 1, 2]:
            n = 'u_s%d_n540_U%d_pm%d_dt250' % (s, round(-u * 10000), pmode)
            run(e, n, 540, 0.0, 160.0, pmode, unif=u)


def stage_unifix(s):
    """the uniform-Phi clock sweep with the initial momentum mapped (pfix = 1).  For a uniform Phi the mapping
    P -> P0/sqrt(1+4Phi) makes the lattice dynamics exactly the Phi = 0 dynamics with time scaled by
    sqrt(1+4Phi), so Z(pmode 2) = 2 and Z(pmode 0) = 2 + Z(pmode 1) become EXACT lattice identities.  Any
    residual deviation of Z(pmode 1) from -1 is then the one genuinely non-trivial part: the lattice cannot
    dilate space, which the (1-2Phi) mass multiplier requires."""
    e = './probe%d' % s
    run(e, 'f_s%d_n540_U0_pm0_dt250' % s, 540, 0.0, 160.0, 0, unif=0.0, pfix=1)
    for u in [-0.01, -0.0063, -0.0025]:
        for pmode in [0, 1, 2]:
            run(e, 'f_s%d_n540_U%d_pm%d_dt250' % (s, round(-u * 10000), pmode),
                540, 0.0, 160.0, pmode, unif=u, pfix=1)


def stage_fallfix(s):
    """the inhomogeneous tests 0 and 2 repeated with the mapped initial momentum"""
    e = './probe%d' % s
    run(e, 'f_s%d_n540_A0_D160_pm0_dt250' % s, 540, 0.0, 160.0, 0, pfix=1)
    for (A, D, pmode) in [(1.0, 160, 0), (1.0, 160, 1), (1.0, 160, 2), (0.5, 160, 0),
                          (1.0, 100, 0), (1.0, 220, 0)]:
        run(e, 'f_s%d_n540_A%d_D%d_pm%d_dt250' % (s, round(10 * A), D, pmode), 540, A, D, pmode, pfix=1)


def stage_hfix(s):
    """spacing refinement of the mapped uniform-Phi clock: does Z(pmode 1) -> -1 as h -> 0?"""
    e = './refprobe%d' % s
    for N in [440, 540, 660]:
        run(e, 'fh_s%d_n%d_U0_pm0_dt250' % (s, N), N, 0.0, 160.0, 0, unif=0.0, scale=N / 540., pfix=1)
        for pmode in [0, 1, 2]:
            run(e, 'fh_s%d_n%d_U63_pm%d_dt250' % (s, N, pmode), N, 0.0, 160.0, pmode,
                unif=-0.0063, scale=N / 540., pfix=1)


def stage_resolve(s):
    """the coordinator's test: compare the RE-SOLVED bound state of the uniform Phi background (pfix = 2, the
    Phi = 0 profile dilated by (1-2Phi)^(-1/2) with its momentum scaled by sqrt(mu/lambda)) against the placed
    packet (pfix = 0) and the momentum-mapped packet (pfix = 1).  If the re-solved state redshifts correctly and
    the placed one does not, the failure is preparation, not geometry."""
    e = './probe%d' % s
    run(e, 'r_s%d_n540_U0_pm0_dt250' % s, 540, 0.0, 160.0, 0, unif=0.0, pfix=2)
    for u in [-0.01, -0.0063]:
        for pmode in [0, 1, 2]:
            run(e, 'r_s%d_n540_U%d_pm%d_dt250' % (s, round(-u * 10000), pmode),
                540, 0.0, 160.0, pmode, unif=u, pfix=2)


def stage_resolveh(s):
    """spacing dependence of the re-solved state: the dilatation is exact only to O((h/R)^2)"""
    e = './refprobe%d' % s
    for N in [440, 540, 660]:
        run(e, 'rh_s%d_n%d_U0_pm0_dt250' % (s, N), N, 0.0, 160.0, 0, unif=0.0, scale=N / 540., pfix=2)
        for pmode in [0, 1]:
            run(e, 'rh_s%d_n%d_U63_pm%d_dt250' % (s, N, pmode), N, 0.0, 160.0, pmode,
                unif=-0.0063, scale=N / 540., pfix=2)


def stage_resolveD(s):
    """tests 0 and 2 in the INHOMOGENEOUS field with the re-solved probe.  The dilatation is exact only for a
    uniform Phi, so here it is applied with the local Phi; the residual is O((R grad Phi / Phi)^2) = O((R/D)^2)."""
    e = './probe%d' % s
    run(e, 'rd_s%d_n540_A0_D160_pm0_dt250' % s, 540, 0.0, 160.0, 0, pfix=2)
    for (A, D, pmode) in [(1.0, 160, 0), (1.0, 160, 1), (1.0, 160, 2), (1.0, 100, 0), (1.0, 220, 0),
                          (0.5, 160, 0), (2.0, 160, 0), (1.0, 130, 0), (1.0, 190, 0)]:
        run(e, 'rd_s%d_n540_A%d_D%d_pm%d_dt250' % (s, round(10 * A), D, pmode), 540, A, D, pmode, pfix=2)


def stage_resolveU(s):
    """field-strength scan of the re-solved uniform-Phi clock: the pmode-2 identity gives the systematic floor"""
    e = './probe%d' % s
    run(e, 'r_s%d_n540_U0_pm0_dt250' % s, 540, 0.0, 160.0, 0, unif=0.0, pfix=2)
    for u in [-0.0025, -0.004, -0.016, -0.025]:
        for pmode in [0, 1, 2]:
            run(e, 'r_s%d_n540_U%d_pm%d_dt250' % (s, round(-u * 10000), pmode),
                540, 0.0, 160.0, pmode, unif=u, pfix=2)


def stage_resolvedt(s):
    e = './probe%d' % s
    run(e, 'r_s%d_n540_U0_pm0_dt125' % s, 540, 0.0, 160.0, 0, unif=0.0, dt=0.125, pfix=2)
    for pmode in [0, 1, 2]:
        run(e, 'r_s%d_n540_U100_pm%d_dt125' % (s, pmode), 540, 0.0, 160.0, pmode,
            unif=-0.01, dt=0.125, pfix=2)


def stage_resolveh2(s):
    """two more spacings for the re-solved clock: the dilatation is exact only to O((h/R)^2), so the residual
    1-3% of the pmode-2 identity should shrink as h/R falls.  Physical box fixed at 540 throughout."""
    e = './refprobe%d' % s
    for N in [400, 500, 600, 720]:
        run(e, 'rh_s%d_n%d_U0_pm0_dt250' % (s, N), N, 0.0, 160.0, 0, unif=0.0, scale=N / 540., pfix=2)
        for pmode in [0, 1, 2]:
            run(e, 'rh_s%d_n%d_U63_pm%d_dt250' % (s, N, pmode), N, 0.0, 160.0, pmode,
                unif=-0.0063, scale=N / 540., pfix=2)


def stage_resolveDbox(s):
    """box convergence of the re-solved inhomogeneous tests (round373 found edge effects between 540 and 660)"""
    e = './probe%d' % s
    run(e, 'rd_s%d_n660_A0_D160_pm0_dt250' % s, 660, 0.0, 160.0, 0, pfix=2)
    for (A, D, pmode) in [(1.0, 160, 0), (1.0, 160, 1), (1.0, 160, 2), (1.0, 220, 0)]:
        run(e, 'rd_s%d_n660_A%d_D%d_pm%d_dt250' % (s, round(10 * A), D, pmode), 660, A, D, pmode, pfix=2)


def stage_resolvedt2(s):
    """third time step for the re-solved clock"""
    e = './probe%d' % s
    run(e, 'r_s%d_n540_U0_pm0_dt625' % s, 540, 0.0, 160.0, 0, unif=0.0, dt=0.0625, pfix=2)
    for pmode in [0, 1, 2]:
        run(e, 'r_s%d_n540_U100_pm%d_dt625' % (s, pmode), 540, 0.0, 160.0, pmode,
            unif=-0.01, dt=0.0625, pfix=2)


def stage_resolveA(s):
    """field-strength scan of the re-solved INHOMOGENEOUS tests, to extrapolate both observables to Phi -> 0"""
    e = './probe%d' % s
    for (A, D) in [(0.25, 160), (0.5, 220), (0.25, 220), (2.0, 220), (0.5, 100), (2.0, 100), (4.0, 220)]:
        run(e, 'rd_s%d_n540_A%d_D%d_pm0_dt250' % (s, round(10 * A), D), 540, A, D, 0, pfix=2)


if __name__ == '__main__':
    globals()['stage_' + sys.argv[1]](int(sys.argv[2]))
