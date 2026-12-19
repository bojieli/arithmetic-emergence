"""Independent continuum C5 evolution in displacement divided by launch amplitude."""

import numpy as np

H = 1 / np.mean(400 / np.array([81, 169, 324, 484, 841]))
A0 = 0.009208151015845567
m = np.sqrt((1 - np.cos(2 * np.pi / 5)) / 4)


def envelope(x):
    return sum(np.exp(-0.5 * ((x + k * 64) / 8) ** 2) for k in range(-3, 4))


def charge(a, b):
    q = np.fft.rfft(a, axis=1, norm="forward")
    p = np.fft.rfft(b, axis=1, norm="forward")
    return (
        -np.imag(
            np.mean(q[:, 1].conj() * p[:, 1] + 2 * q[:, 2].conj() * p[:, 2], axis=1)
        )
        * 64
    )


def simulate(n, stride, constant=False):
    # Entire amplitude panel integrated together. The spatially homogeneous launch
    # needs just one spatial point and no derivative.
    amp = np.array([0] + [A0 * 2.0**j for j in range(-5, 4)])[:, None, None]
    x = np.arange(n) * 64 / n - 32
    field = np.ones(n) if constant else envelope(x)
    phase = np.arange(5)[None, :, None] * 2 * np.pi / 5
    u = np.broadcast_to(np.cos(phase) * field, (10, 5, n))
    v = np.broadcast_to(m * np.sin(phase) * field, (10, 5, n))
    y = np.stack([u, v])
    mult = -H * (2 * np.pi * np.fft.rfftfreq(n, d=64 / n)) ** 2

    def rhs(y):
        u, v = y
        z = u * (2 + amp * u)
        F = (2 * z - np.roll(z, 1, 1) - np.roll(z, -1, 1)) * (1 + amp * u) / 16
        lap = 0 if constant else np.fft.irfft(mult * np.fft.rfft(u), n=n)
        return np.stack([v, lap - F])

    dt = 0.128 / stride
    trace = [charge(*y)]
    for i in range(stride * 250):
        a = rhs(y)
        b = rhs(y + dt * a * 0.5)
        c = rhs(y + dt * b * 0.5)
        d = rhs(y + dt * c)
        y += dt * (a + 2 * b + 2 * c + d) / 6
        if (i + 1) % stride == 0:
            trace.append(charge(*y))
    return np.array(trace)


if __name__ == "__main__":
    # RK4 has small global dissipation. Record the linear baseline and use
    # timestep halving to estimate truncation effects on very small changes.
    np.savez_compressed(
        "reference.npz",
        coarse=simulate(64, 16),
        fine=simulate(128, 32),
        constant=simulate(1, 32, True),
    )
