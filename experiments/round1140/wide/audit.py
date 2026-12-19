"""Check exact solver equivalence and an independent vectorized inverse windows sample."""

from pathlib import Path

import numpy as np

from score import T, windows


def sources():
    source = Path("overtone.cu").read_text()
    ref = Path("../../round1128/width/overtone.cu").read_text()
    fast = Path("../../round1132/speed/overtone.cu").read_text()
    prev = Path("../../round1136/convergence/overtone.cu").read_text()
    expected = "int L=v>.4?7000:6000,U=L;"
    assert ref.replace("int L=6000,U=6000;", expected) == source
    assert (
        fast.replace("int L=7000,U=7000;", expected).replace(
            "width=pad==4?70.:140/(1+sqrt(5.))", "width=70."
        )
        == source
    )
    assert prev.replace("width=140/(1+sqrt(5.))", "width=70.") == source
    print("Solver source comparisons passed.")
    for file in ["reduce.py", "centroid.py", "aperture.py"]:
        d = Path(file).read_bytes()
        for root in [
            "../../round1128/width",
            "../../round1132/speed",
            "../../round1136/convergence",
        ]:
            assert d == (Path(root) / file).read_bytes()
    print("Nominal, centroid and energy aperture reductions identical.")


def test_intervals():
    for v in [0.3, 0.5]:
        tau = T * np.sqrt(1 - v**2)
        age = tau + 0.35 * np.sin(T / 47)
        for step in [10, 15]:
            z = windows(age - tau, v, 1000, step)
            i = T[2000::step]
            delta = tau[i, None] - tau[i]
            mask = delta >= 1000
            x = 1e6 * ((age[i, None] - age[i])[mask] / delta[mask] - 1)
            np.testing.assert_allclose(np.max(abs(x)), z["worst"], rtol=0, atol=1e-8)
            np.testing.assert_allclose(
                np.sqrt(np.mean(x * x)), z["rms"], rtol=0, atol=1e-8
            )
            assert z["low"] == np.count_nonzero(x < -500)
            assert z["high"] == np.count_nonzero(x > 500)
            assert z["count"] == len(x)
    print("Independent synthetic duration, extrema, RMS and threshold checks passed.")


if __name__ == "__main__":
    sources()
    test_intervals()
