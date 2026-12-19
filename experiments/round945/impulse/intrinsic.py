"""R945 secondary scores. Run directly, never import as intrinsic."""
import os
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline

HERE = Path(__file__).resolve().parent


def target(speed):
    # score.measure already expresses speed in neutral wave units.
    assert np.isfinite(speed) and abs(speed) < 1
    return -1e6 * speed**2 / (1 + np.sqrt(1 - speed**2))


def rates(clock, channels, q, site):
    assert channels.shape == (721, 125) and np.isfinite(channels).all()
    _, cal = clock.table(site, 'project', 'ellipse')
    reading = clock.emit(channels, q, cal, clock.coeff)
    assert np.isfinite(reading).all() and np.all(np.diff(reading, axis=0) > 0)
    return clock.scored(np.arange(721), reading, cal['l'][1][:721, 0],
                        [(480, 680)])[0]


def check(clock, score):
    for q in 'lmp':
        b = score.reference(q, 1)
        for site in (1, 0):
            rest = clock.iso(q, site)
            np.testing.assert_allclose(rates(clock, rest[:721], q, site), 0, atol=1e-5)
            for speed in (.004, .008):
                ratio = np.sqrt(1 - speed**2)
                tt = np.arange(721) * ratio
                a = b[:721].copy()
                a[:, 3] = np.arange(721) * speed * score.c
                a[:, 6] = score.CubicSpline(b[:, 0], b[:, 6])(tt)
                measured, rate = score.extract(a, b)
                np.testing.assert_allclose([measured, rate], [speed, target(speed)],
                                           atol=.01, rtol=0)
                signal = make_interp_spline(np.arange(1081), rest, k=7)(tt)
                raw, corrected = rates(clock, signal, q, site)
                error = np.array([raw, corrected]) - target(measured)
                print('synthetic', q, 'site', site, 'speed', measured,
                      'raw and corrected error ppm', error)
                assert np.max(abs(error)) < .1


def run(clock, score):
    for law in ['low', 'high']:
        print('law site species v predicted primary raw941 corrected941 '
              'primary_error raw941_error corrected941_error (ppm)')
        rows = {1: [], 0: []}
        for q in 'lmp':
            try:
                v, primary = score.measure(law, q, j=1)
                bank = np.load(f'{law}_{q}200_.04_720_2.npy', allow_pickle=False)
            except FileNotFoundError as exc:
                print('pending', law, q, exc.filename or str(exc))
                continue
            assert bank.shape == (721, 2, 125)
            recorded = np.loadtxt(f'{law}_{q}200_.04_720_2.txt').reshape(721, 2, 3, 10)
            np.testing.assert_allclose(clock.V.phase(bank[:, 1]), recorded[:, 0, 1, 6],
                                       atol=1e-8, rtol=0)
            for site, name in [(1, 'tracked'), (0, 'fixed')]:
                raw, corrected = rates(clock, bank[:, site], q, site)
                shifts = np.array([primary, raw, corrected])
                errors = shifts - target(v)
                rows[site].append(errors)
                print(law, name, q, *[f'{x:.9f}' for x in (v, target(v), *shifts, *errors)])
        for site, name in [(1, 'tracked'), (0, 'fixed')]:
            if len(rows[site]) == 3:
                errors = np.stack(rows[site])
                peak = np.max(abs(errors), axis=0)
                spread = np.ptp(errors, axis=0)
                print(law, name, 'primary, raw941, corrected941',
                      'RMS', np.mean(errors**2, axis=0)**.5, 'max', peak,
                      'range', spread, 'within thresholds', (peak < 2) & (spread < 2))


if __name__ == '__main__':
    # R941 imports its own sibling intrinsic.py. Avoid the name collision.
    sys.dont_write_bytecode = True
    os.chdir(HERE)
    import importlib.util as lib
    spec = lib.spec_from_file_location("score945", HERE / "score.py")
    score = lib.module_from_spec(spec)
    spec.loader.exec_module(score)
    sys.path.insert(0, str(HERE.parents[1] / 'round941' / 'intrinsic'))
    import integrate
    if sys.argv[1:] == ['--test']:
        check(integrate, score)
    elif not sys.argv[1:]:
        run(integrate, score)
    else:
        raise SystemExit('Usage: python intrinsic.py [--test]')
