#!/usr/bin/env python3
"""Parameter-free trajectory predictions for the round409 flyby.

For each theory the MOVER is integrated in the field of the source, using the
*measured* source trajectory as input, so that the two-body recoil is taken from
the data rather than modelled.  No quantity is fitted.

Nordstrom (R404 metric g = rho^2 eta, R413 identity):
    L = -m rho sqrt(1-v^2),  p = m rho gamma v,  dp/dt = -(m/gamma) grad rho
    rho = 1 + phi_S,  phi_S(x) = seed * S_tab(r'),  r'^2 = r_perp^2 + gamma_S^2 d_par^2
    (S_tab is the solver's own tabulated static profile; S_tab(r) -> -G q / r with
     G = 1/(4 pi) and q = seed * m0 * c0 the packet's scalar charge.)
Newton: dv/dt = -grad Phi, Phi = -G M / r, non-relativistic inertia.
GR (linearised isotropic Schwarzschild, massive test particle):
    dv/dt = -(1+v^2) grad Phi + 4 v (v . grad Phi)
All three reduce to the same force at v -> 0 and give deflection angles
(2GM/b)(1-v^2)/v^2, (2GM/b)/v^2, (2GM/b)(1+v^2)/v^2 at first order.
"""
import numpy as np, struct, math

G = 1.0 / (4.0 * math.pi)


def load_profile(path='profile1.bin'):
    d = np.fromfile(path, dtype=np.float64)
    p = d[:9]
    n = int(p[8])
    U = d[9:9 + n]
    S = d[9 + n:9 + 2 * n]
    return p, U, S


class Field:
    """static scalar profile of one packet, amplitude factor seed."""

    def __init__(self, seed, p, S):
        self.seed = seed
        self.p = p
        self.S = S
        self.n = int(p[8])
        self.qGM = seed * p[0] * p[1] / (4 * math.pi)   # = G*charge, asymptote -qGM/r

    def phi(self, r):
        a = r * 100.0
        i = np.minimum(np.int64(a), self.n - 2)
        far = a + 1 >= self.n
        val = np.where(far, -self.p[0] * self.p[1] / (4 * math.pi * np.maximum(r, 1e-9)),
                       self.S[i] + (self.S[np.minimum(i + 1, self.n - 1)] - self.S[i]) * (a - i))
        return self.seed * val

    def dphi(self, r, h=0.02):
        return (self.phi(r + h) - self.phi(r - h)) / (2 * h)

    def point_phi(self, r):
        return float(self.phi(np.array([r]))[0])

    def point_dphi(self, r):
        return float(self.dphi(np.array([r]))[0])


def src_state(t, ts, ys, ws):
    """interpolate the measured source position and velocity at time t."""
    y = np.interp(t, ts, ys)
    w = np.interp(t, ts, ws)
    dt = 1e-3
    vy = (np.interp(t + dt, ts, ys) - np.interp(t - dt, ts, ys)) / (2 * dt)
    vw = (np.interp(t + dt, ts, ws) - np.interp(t - dt, ts, ws)) / (2 * dt)
    return np.array([0.0, y, w]), np.array([0.0, vy, vw])


def grad_field(F, dx, usrc):
    """gradient of the source's scalar field at separation dx, source moving usrc.
    Lorentz-contracted along the source velocity (scalar field, boosted source)."""
    u = np.linalg.norm(usrc)
    if u < 1e-8:
        r = np.linalg.norm(dx)
        return F.point_dphi(r) * dx / max(r, 1e-9), F.point_phi(r)
    nh = usrc / u
    g = 1.0 / math.sqrt(max(1e-12, 1 - u * u))
    dpar = float(dx @ nh)
    dperp = dx - dpar * nh
    rp = math.sqrt(float(dperp @ dperp) + (g * dpar) ** 2)
    dS = F.point_dphi(rp)
    # d r'/d x = (dperp + g^2 dpar nh)/r'
    return dS * (dperp + g * g * dpar * nh) / max(rp, 1e-9), F.point_phi(rp)


def integrate(theory, F, GM, m_rest, x0, v0, T, ts, ys, ws, dt=0.05):
    """returns t, y, w arrays for the mover."""
    x = np.array(x0, float)
    v = np.array(v0, float)
    if theory == 'nordstrom':
        g = 1 / math.sqrt(1 - v @ v)
        xs, us = src_state(0.0, ts, ys, ws)
        _, phi = grad_field(F, x - xs, us)
        p = m_rest * (1 + phi) * g * v
    out_t, out_y, out_w = [0.0], [x[1]], [x[2]]
    n = int(T / dt)
    for k in range(n):
        t = k * dt
        xs, us = src_state(t, ts, ys, ws)
        d = x - xs
        if theory == 'nordstrom':
            gr, phi = grad_field(F, d, us)
            gam = 1 / math.sqrt(max(1e-12, 1 - v @ v))
            dp = -(m_rest / gam) * gr
            p = p + dp * dt
            # invert p = m (1+phi) gamma v
            P = p / (m_rest * (1 + phi))
            v = P / math.sqrt(1 + P @ P)
        else:
            r = np.linalg.norm(d)
            gPhi = GM * d / r ** 3          # grad of Phi = -GM/r
            if theory == 'newton':
                a = -gPhi
            elif theory == 'gr':
                a = -(1 + v @ v) * gPhi + 4 * v * (v @ gPhi)
            else:
                raise ValueError(theory)
            v = v + a * dt
        x = x + v * dt
        out_t.append(t + dt)
        out_y.append(x[1])
        out_w.append(x[2])
    return np.array(out_t), np.array(out_y), np.array(out_w)


def angle_of(cw, cy, b, w0, frac=0.7):
    lim = frac * w0
    inn = (cw <= -lim) & (cw >= -w0 - 1)
    outw = cw >= lim
    if inn.sum() < 5 or outw.sum() < 5:
        return float('nan')
    si = np.polyfit(cw[inn], cy[inn], 1)[0]
    so = np.polyfit(cw[outw], cy[outw], 1)[0]
    return float(np.arctan(si) - np.arctan(so))
