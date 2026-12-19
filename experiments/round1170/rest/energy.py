"""Independent evaluation of the discrete Gaussian launch energy.
Orthogonality of the five label phases removes first/second harmonic cross terms.
The cylindrical ρ and z sums factorize. The axis weight mirrors the CUDA quadrature.
"""

import numpy as np


def energy(v, h=1.0, width=70.0, amplitude=0.009208151015845567, harmonic=2):
    angle = 2 * harmonic * np.pi / 5
    mass2 = (1 - np.cos(angle)) / 4
    gamma = 1 / np.sqrt(1 - v * v)
    omega = gamma * np.sqrt(mass2)
    axial = width / gamma
    z = np.arange(-1500, 1501) * h
    r = np.arange(1501) * h
    volume = 2 * np.pi * r * h
    volume[0] = np.pi * h * h / 4

    def profile(z):
        return np.exp(-0.5 * (z / axial) ** 2 + 1j * v * omega * z)

    def radial(r):
        return amplitude * np.exp(-0.5 * (r / width) ** 2)

    def derivative(f, x):
        return (f(x - 2 * h) - 8 * f(x - h) + 8 * f(x + h) - f(x + 2 * h)) / (12 * h)

    def rr(u):
        return np.sum(volume * abs(u) ** 2)

    def zz(u):
        return np.sum(abs(u) ** 2) * h

    a, b = radial(r), profile(z)
    kinetic = rr(a) * zz(b * (v * z / axial**2 - 1j * omega)) / 4
    gradient = (
        rr(derivative(radial, r)) * zz(b) + rr(a) * zz(derivative(profile, z))
    ) / 4
    potential = (
        rr(a) * zz(b) * mass2 / 4
        + rr(a * a) * zz(b * b) * (1 - np.cos(2 * angle)) / 256
    )
    return kinetic + gradient + potential


if __name__ == "__main__":
    for v in (0, 0.3, 0.5):
        print(v, energy(v))
