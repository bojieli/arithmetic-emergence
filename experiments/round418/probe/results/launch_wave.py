"""Driver for wave.cu.  omega is always the exact lattice symbol, so the launch is a travelling eigenmode of the
Phi = 0 lattice.  Writes out/<name>.dat and out/<name>.json.   python3 launch_wave.py <stage>
"""
import json, math, os, subprocess as sp, sys, time
from pathlib import Path
import symbols

OUT = Path('out'); OUT.mkdir(exist_ok=True)


def run(name, nx, ny, nw, dt, tmax, period, amp, k, bx, w0, sp_, sl, A, rc, unif, pmode, plane, fp64=False):
    om = symbols.axis(k)['omega'] if k > 0 else 0.0
    args = [nx, ny, nw, dt, tmax, period, amp, k, om, bx, w0, sp_, sl, A, rc, unif, pmode, plane]
    f = OUT / (name + '.dat')
    if f.exists() and (OUT / (name + '.json')).exists():
        print('skip', name, flush=True); return
    exe = './wave64' if fp64 else './wave'
    t0 = time.time()
    with open(str(f) + '.tmp', 'w') as o, open(str(OUT / (name + '.err')), 'w') as e:
        sp.run([exe, *map(str, args)], stdout=o, stderr=e, check=True)
    os.rename(str(f) + '.tmp', str(f))
    (OUT / (name + '.json')).write_text(json.dumps(dict(
        args=args, name=name, k=k, A=A, b=bx, w0=w0, sperp=sp_, spar=sl, rc=rc, unif=unif,
        pmode=pmode, plane=plane, dt=dt, nx=nx, ny=ny, nw=nw, amp=amp, omega=om, fp64=fp64,
        tmax=tmax, secs=time.time() - t0, sym=symbols.axis(k) if k > 0 else {})))
    print('done', name, '%.1f s' % (time.time() - t0), flush=True)


def kc(nw, ktarget):
    """nearest k with k*nw = 2 pi n, so a plane wave along w is exactly periodic"""
    return 2 * math.pi * max(1, round(ktarget * nw / (2 * math.pi))) / nw


# ---------------------------------------------------------------- validation gates V3, V4
def stage_gates(N=200, dts=(0.25,)):
    for dt in dts:
        for kt in [0.1, 0.2, 0.4]:
            k = kc(N, kt)
            for unif in [0.0, -0.01]:
                for pmode in ([0] if unif == 0 else [0, 1, 2]):
                    run('g_k%03d_u%d_pm%d_dt%d' % (round(1000 * k), round(-10000 * unif), pmode, round(1000 * dt)),
                        N, N, N, dt, 800, 4, 1e-3, k, 0, 0, 0, 0, 0.0, 24, unif, pmode, 1, fp64=True)


# ---------------------------------------------------------------- test 1 bending
def bend(nx, nw, dt, amp, kt, A, b, pmode, sperp=32, tmax=200, rc=24, fp64=False):
    k = kc(nw, kt)
    nm = 'b_%dx%d_k%03d_A%d_b%d_pm%d_dt%d_a%d_s%d%s' % (
        nx, nw, round(1000 * k), round(10 * A), b, pmode, round(1000 * dt), round(1e5 * amp), sperp,
        '_f64' if fp64 else '')
    run(nm, nx, nx, nw, dt, tmax, 1, amp, k, b, 0, sperp, 0, A, rc, 0.0, pmode, 2, fp64=fp64)


def stage_bend():
    for (A, b, pmode) in [(2.0, 112, 0), (0.0, 112, 0), (2.0, 80, 0), (2.0, 160, 0),
                          (4.0, 112, 0), (2.0, 112, 1), (2.0, 112, 2)]:
        bend(512, 320, 0.25, 1e-3, 0.2, A, b, pmode)
    for kt in [0.1, 0.4]:                       # wavelength scan: the (k h)^6 artefact
        for A in [2.0, 0.0]:
            bend(512, 320, 0.25, 1e-3, kt, A, 112, 0)


def stage_bend2():                              # convergence: time step, amplitude, transverse box
    for (A, pmode) in [(2.0, 0), (0.0, 0)]:
        bend(512, 320, 0.125, 1e-3, 0.2, A, 112, pmode)
        bend(512, 320, 0.25, 2e-3, 0.2, A, 112, pmode)
        bend(640, 320, 0.25, 1e-3, 0.2, A, 112, pmode)
        bend(512, 640, 0.25, 1e-3, 0.2, A, 112, pmode)


def stage_bendh():                              # matched physics with h halved
    bend(512, 320, 0.25, 1e-3, 0.2, 2.0, 112, 0, sperp=32, tmax=200, rc=24)
    bend(512, 320, 0.25, 1e-3, 0.2, 0.0, 112, 0, sperp=32, tmax=200, rc=24)
    bend(1024, 640, 0.125, 1e-3, 0.1, 4.0, 224, 0, sperp=64, tmax=400, rc=48)
    bend(1024, 640, 0.125, 1e-3, 0.1, 0.0, 224, 0, sperp=64, tmax=400, rc=48)


def stage_bendw():
    """Beam-width and impact-parameter scan.  A beam of transverse width sperp in a 1/r^2 gradient samples the
    gradient non-locally; the estimator bias scales as (sperp/b)^2, and the beam's transverse wavenumber spread
    shifts its effective omega as 1/(4 sperp^2 k^2).  Scanning both exposes and extrapolates the two systematics."""
    for (nx, b, sp_, A) in [(768, 224, 48, 4.0), (768, 224, 32, 4.0), (768, 224, 24, 4.0),
                            (512, 112, 32, 2.0), (512, 112, 22, 2.0), (512, 112, 16, 2.0),
                            (1024, 336, 32, 6.0), (1024, 336, 48, 6.0)]:
        # the softening radius must keep 1 + 4 Phi(0) = 1 - 6A/rc well away from zero, or the kinetic
        # multiplier changes sign at the core and the run blows up: rc = max(24, 12 A) gives 1 - 0.5 = 0.5
        rc = max(24, int(12 * A))
        for AA in [A, 0.0]:
            bend(nx, 320, 0.25, 1e-3, 0.2, AA, b, 0, sperp=sp_, tmax=100, rc=rc)


# ---------------------------------------------------------------- test 3 Shapiro delay
def shap(nx, nw, dt, kt, A, b, pmode, sperp=60, spar=45, w0=-250, fp64=False):
    assert abs(w0) + 4 * spar + 10 < nw // 2, (nw, w0, spar)
    nm = 's_%dx%d_k%03d_A%d_b%d_pm%d_dt%d_p%d%s' % (
        nx, nw, round(1000 * kt), round(10 * A), b, pmode, round(1000 * dt), sperp, '_f64' if fp64 else '')
    run(nm, nx, nx, nw, dt, 2 * abs(w0), 4, 1e-3, kt, b, w0, sperp, spar, A, 24, 0.0, pmode, 0, fp64=fp64)


def stage_shapiro():
    for (A, b, pmode, kt) in [(2.0, 150, 0, 0.2), (0.0, 150, 0, 0.2), (4.0, 150, 0, 0.2),
                              (2.0, 150, 1, 0.2), (2.0, 150, 2, 0.2),
                              (2.0, 150, 0, 0.1), (0.0, 150, 0, 0.1)]:
        shap(768, 900, 0.25, kt, A, b, pmode)


def stage_shapiro2():                           # convergence: transverse box, longitudinal box, time step
    for (A, pmode) in [(2.0, 0), (0.0, 0)]:
        shap(640, 900, 0.25, 0.2, A, 150, pmode)
        shap(768, 1100, 0.25, 0.2, A, 150, pmode)
        shap(768, 900, 0.125, 0.2, A, 150, pmode)


def stage_bendA():
    """weak-field convergence: the first-order prediction is 2-beta', and second-order terms are O(4 Phi) ~ few %,
    so the coefficient must be extrapolated to Phi -> 0.  rc fixed at 24 throughout so that only A changes."""
    for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
        bend(512, 320, 0.25, 1e-3, 0.2, A, 112, 0, sperp=32, tmax=200, rc=24)


def stage_shapA():
    for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
        shap(768, 900, 0.25, 0.2, A, 150, 0)


def stage_bendk():
    """wavelength scan at fixed geometry: the pre-registered lattice artefact is a relative coupling
    beta'(k) = 23.06 (k h)^6, which multiplies the bending coefficient by (1 - beta'/2)."""
    for kt in [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]:
        for A in [4.0, 0.0]:
            bend(768, 320, 0.25, 1e-3, kt, A, 224, 0, sperp=48, tmax=200, rc=48)


def stage_bendh3():
    """three spacings at matched physics (h, h/2, h/4 in lattice units) for the bending coefficient"""
    bend(512, 320, 0.25, 1e-3, 0.4, 2.0, 56, 0, sperp=16, tmax=100, rc=24)
    bend(512, 320, 0.25, 1e-3, 0.4, 0.0, 56, 0, sperp=16, tmax=100, rc=24)
    bend(512, 320, 0.25, 1e-3, 0.2, 2.0, 112, 0, sperp=32, tmax=200, rc=24)
    bend(512, 320, 0.25, 1e-3, 0.0, 0.0, 112, 0, sperp=32, tmax=200, rc=24)
    bend(1024, 640, 0.125, 1e-3, 0.1, 4.0, 224, 0, sperp=64, tmax=400, rc=48)
    bend(1024, 640, 0.125, 1e-3, 0.1, 0.0, 224, 0, sperp=64, tmax=400, rc=48)


def stage_bendpm():
    for pm in [1, 2]:
        for kt in [0.2, 0.4]:
            bend(512, 320, 0.25, 1e-3, kt, 2.0, 112, pm, sperp=32, tmax=200, rc=24)


def stage_shapk():
    for kt in [0.1, 0.15, 0.3, 0.4]:
        for A in [2.0, 0.0]:
            shap(768, 900, 0.25, kt, A, 150, 0)


def stage_shapb():
    for b in [100, 200, 250]:
        for A in [2.0, 0.0]:
            shap(768, 900, 0.25, 0.2, A, b, 0)


def stage_shappm():
    for pm in [1, 2]:
        shap(768, 900, 0.25, 0.2, 2.0, 150, pm)


def stage_shaplong():
    """longer lever arm: the closed form 2 A ln(4 x1 x2 / b^2) grows with the box, so a longer box
    both sharpens the delay and tests the logarithm"""
    for nw in [1300, 1700]:
        for A in [2.0, 0.0]:
            shap(640, nw, 0.25, 0.2, A, 150, 0)


def stage_shapwk():
    """weak-field extrapolation of the delay at a second impact parameter"""
    for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
        shap(768, 900, 0.25, 0.2, A, 250, 0)


def stage_bendwk():
    for b, nx in [(224, 768), (336, 1024)]:
        for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
            bend(nx, 320, 0.25, 1e-3, 0.2, A, b, 0, sperp=48, tmax=200, rc=24)


def stage_bendfine():
    for dt in [0.125, 0.0625]:
        for A in [2.0, 0.0]:
            bend(512, 320, dt, 1e-3, 0.2, A, 112, 0, sperp=32, tmax=200, rc=24)


def stage_weak64():
    """fp32 cannot resolve the centroid shift at small A (the shift is ~0.1 site on a coordinate of ~112),
    so the weak-field extrapolation of both light coefficients is redone in double precision."""
    for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
        bend(512, 320, 0.25, 1e-3, 0.2, A, 112, 0, sperp=32, tmax=200, rc=24, fp64=True)
    for A in [0.25, 0.5, 1.0, 2.0, 0.0]:
        shap(512, 900, 0.25, 0.2, A, 150, 0, fp64=True)


def stage_strong64():
    """second-order field effects at fixed geometry, in double precision: Phi_beam = -A/b runs from
    -0.0045 to -0.0714 at b = 112.  rc is raised with A so that 1 + 4 Phi(0) = 1 - 6A/rc stays near 1/2."""
    for A in [4.0, 8.0]:
        bend(512, 320, 0.25, 1e-3, 0.2, A, 112, 0, sperp=32, tmax=200, rc=max(24, int(12 * A)), fp64=True)


def stage_bendk64():
    """the pre-registered (k h)^6 artefact, in double precision: the bending coefficient is 2 - beta'(k),
    with beta' = 2.20e-5, 1.21e-3 and 4.51e-2 at k = 0.1, 0.2, 0.4."""
    for kt in [0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5]:
        for A in [1.0, 0.0]:
            bend(512, 320, 0.25, 1e-3, kt, A, 112, 0, sperp=32, tmax=200, rc=24, fp64=True)


def stage_shapwk64():
    for b in [100, 200, 250]:
        for A in [0.5, 1.0, 0.0]:
            shap(512, 900, 0.25, 0.2, A, b, 0, fp64=True)


def stage_bendpm64():
    """mass-only and kinetic-only light controls: predicted -2 A beta' (essentially zero) and 4 A"""
    for pm in [1, 2]:
        for kt in [0.2, 0.4]:
            for A in [1.0, 0.0]:
                bend(512, 320, 0.25, 1e-3, kt, A, 112, pm, sperp=32, tmax=200, rc=24, fp64=True)


def stage_bendbox64():
    for nx, nw in [(640, 320), (512, 480), (768, 320)]:
        for A in [1.0, 0.0]:
            bend(nx, nw, 0.25, 1e-3, 0.2, A, 112, 0, sperp=32, tmax=200, rc=24, fp64=True)


def stage_shapk64():
    """fp64 wavelength scan of the delay: the exact factor is 2 - 7 beta'(k), which falls to 1.684 at k = 0.4,
    so this is a sharp positive test of the (k h)^6 artefact in a second observable."""
    for kt in [0.1, 0.15, 0.25, 0.3, 0.4]:
        for A in [1.0, 0.0]:
            shap(512, 900, 0.25, kt, A, 150, 0, fp64=True)


def stage_bendh64():
    """matched-physics spacing pair for the bending coefficient, in double precision"""
    bend(512, 320, 0.25, 1e-3, 0.4, 1.0, 56, 0, sperp=16, tmax=100, rc=24, fp64=True)
    bend(512, 320, 0.25, 1e-3, 0.4, 0.0, 56, 0, sperp=16, tmax=100, rc=24, fp64=True)
    bend(1024, 640, 0.125, 1e-3, 0.1, 2.0, 224, 0, sperp=64, tmax=400, rc=48, fp64=True)
    bend(1024, 640, 0.125, 1e-3, 0.1, 0.0, 224, 0, sperp=64, tmax=400, rc=48, fp64=True)


def stage_bendamp64():
    """amplitude scan: the long-wave branch should be linear, so the coefficient must not move"""
    for amp in [3e-4, 1e-3, 3e-3, 1e-2]:
        for A in [1.0, 0.0]:
            bend(512, 320, 0.25, amp, 0.2, A, 112, 0, sperp=32, tmax=200, rc=24, fp64=True)


def stage_bendgrid64():
    """fp64 (k, b) grid for the bending coefficient: 2 - beta'(k) must hold at every impact parameter, and the
    k dependence is the pre-registered (k h)^6 artefact.  This is the deepest single stage; it doubles as the
    8-hour queue."""
    for kt in [0.1, 0.2, 0.3, 0.4]:
        for b in [80, 112, 160, 224]:
            for A in [1.0, 0.0]:
                bend(640, 320, 0.25, 1e-3, kt, A, b, 0, sperp=32, tmax=200, rc=24, fp64=True)


def stage_shapgrid64():
    for kt in [0.15, 0.2, 0.3]:
        for b in [100, 150, 200]:
            for A in [1.0, 0.0]:
                shap(512, 900, 0.25, kt, A, b, 0, fp64=True)


if __name__ == '__main__':
    globals()['stage_' + sys.argv[1]]()
