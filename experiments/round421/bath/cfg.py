"""R421 production configuration table. Imported by predict.py (pre-registration) and run.py."""
import numpy as np
import lat as LT


def LTg(kap, h=1.0):
    return LT.gsym(kap) / h**2 + LT.msym(kap)

# bath kinds:
#   ('chg', js)    : lowest |charge|=1 Bloch band at Bloch momenta qb = 2*pi*j/L for j in js
#   ('nrad', ns)   : counter-uniform (massless branch) standing waves at lattice momentum 2*pi*n/L
#   ('nmass', js)  : lowest massive NEUTRAL (counter-uniform-breaking) band at qb = 2*pi*j/L
#   ('lump', (n0,w)): localized charged packet, centre L/2, gaussian width w, built from the qb=0 mode
# probe: counter-uniform cos(k x) displacement at k = 2*pi*n/L, zero velocity, amplitude pa.

# COLD: all five bands of the |charge|=1 sector at Bloch momentum 0. Every such state has period
# 5 in x, so (i) chi = 1 EXACTLY (G is a five-step gradient and annihilates it) and (ii) the bath
# puts no power in the long-wave sector, which is where the response probe lives -- so the probe
# measurement is not contaminated by the bath's own content at the probe wavenumber.
COLD = ('chgb', [0, 1, 2, 3, 4])
HOT1 = ('chg', [100])            # qb = pi/5 at L=1000 (period 10 in x): chi = 0.4183 at h=1
RAD16 = ('nrad', [16, -16])
RAD32 = ('nrad', [32, -32])
RADP = ('nrad', [100, -100])     # radiation bath for the response runs: away from every probe k


def configs():
    C = {}

    def add(name, **kw):
        d = dict(L=1000, h=1.0, dt=0.05, T=1500.0, pin=False, bath=None, eb=0.0,
                 probe_n=0, pa=0.0, seed=421)
        d.update(kw); C[name] = d

    # ---------------- X5-A: static long-wave response, with and without a bath -------------
    # The run length is four free periods of the response: long enough for the one-parameter
    # fit of the driven solution, short enough to stay clear of the long-wave instability that
    # a dense bath develops (diag.py). Bath energies 1e-6 and 1e-5, where diag.py finds no
    # growth at all out to T = 1500.
    for n in (4, 8, 16, 32):
        per = 2 * np.pi / np.sqrt(LTg(2 * np.pi * n / 1000))
        T = 4 * per
        add(f'r_none_k{n}',  probe_n=n, pa=1e-5, pin=True, T=T)
        add(f'r_cold1_k{n}', probe_n=n, pa=1e-5, pin=True, T=T, bath=COLD, eb=1e-6)
        add(f'r_cold10_k{n}', probe_n=n, pa=1e-5, pin=True, T=T, bath=COLD, eb=1e-5)
        add(f'r_hot10_k{n}', probe_n=n, pa=1e-5, pin=True, T=T, bath=HOT1, eb=1e-5)
        add(f'r_rad10_k{n}', probe_n=n, pa=1e-5, pin=True, T=T, bath=RADP, eb=1e-5)
    # controls / convergence on the response
    add('r_cold10_k8_free', probe_n=8, pa=1e-5, pin=False, T=500., bath=COLD, eb=1e-6)
    add('r_cold10_k8_dt2',  probe_n=8, pa=1e-5, pin=True, T=500., bath=COLD, eb=1e-5, dt=0.025)
    add('r_cold10_k8_amp',  probe_n=8, pa=4e-5, pin=True, T=500., bath=COLD, eb=1e-5)
    add('r_cold10_k8_seed', probe_n=8, pa=1e-5, pin=True, T=500., bath=COLD, eb=1e-5, seed=1421)
    add('r_cold10_k8_h5',   probe_n=8, pa=1e-5, pin=True, T=500., bath=COLD, eb=1e-5, h=0.5)
    add('r_none_k4_L2000',   L=2000, probe_n=4, pa=1e-5, pin=True, T=2000.)
    add('r_cold10_k4_L2000', L=2000, probe_n=4, pa=1e-5, pin=True, T=2000., bath=COLD, eb=1e-5)
    add('r_cold10_k8_L2000', L=2000, probe_n=8, pa=1e-5, pin=True, T=1000., bath=COLD, eb=1e-5)

    # ---- s_* : scan of the long-wave self-energy against the bath's chi (post-hoc addition,
    # not pre-registered; designed after the r_* runs showed a negative, k-independent shift)
    for j in (0, 20, 40, 60, 80, 100):
        bth = ('chg', [j, -j]) if j else ('chg', [0])
        for n in (8, 16):
            per = 2 * np.pi / np.sqrt(LTg(2 * np.pi * n / 1000))
            add(f's_j{j}_k{n}', probe_n=n, pa=1e-5, pin=True, T=4 * per, bath=bth, eb=1e-5)
    for eb in (1e-6, 1e-5, 1e-4):
        per = 2 * np.pi / np.sqrt(LTg(2 * np.pi * 8 / 1000))
        add(f's_e{eb:.0e}_j0', probe_n=8, pa=1e-5, pin=True, T=4 * per, bath=('chg', [0]), eb=eb)
        add(f's_e{eb:.0e}_j100', probe_n=8, pa=1e-5, pin=True, T=4 * per, bath=HOT1, eb=eb)
        add(f's_e{eb:.0e}_rad', probe_n=8, pa=1e-5, pin=True, T=4 * per, bath=RADP, eb=eb)
        add(f's_e{eb:.0e}_nm', probe_n=8, pa=1e-5, pin=True, T=4 * per, bath=('nmass', [1]), eb=eb)

    # ---------------- X5-B: drift of the mean amplitude (free background) -----------------
    # bath energy density kept small so that the run is short compared with the collapse time
    # sqrt(2/e_bath): at e=1e-6 that is 1414, and T=300 moves <q> by about 0.045.
    add('d_none',      T=300.)
    add('d_cold_e1',   T=300., bath=COLD, eb=1e-6)
    add('d_cold_e4',   T=150., bath=COLD, eb=4e-6)
    add('d_cold_e16',  T=75.,  bath=COLD, eb=16e-6)
    add('d_cold_e1_dt2',  T=300., bath=COLD, eb=1e-6, dt=0.025)
    add('d_cold_e1_seed', T=300., bath=COLD, eb=1e-6, seed=1421)
    add('d_cold_e1_h5',   T=300., bath=COLD, eb=1e-6, h=0.5)
    # box doubling at fixed TOTAL bath energy: e_bath halves, drift rate must halve
    add('d_cold_e1_L2000',     L=2000, T=300., bath=COLD, eb=0.5e-6)
    add('d_cold_e1_L2000_den', L=2000, T=300., bath=COLD, eb=1e-6)   # fixed density control
    add('d_cold_e1_L4000',     L=4000, T=300., bath=COLD, eb=0.25e-6)
    # sector controls
    add('d_hot_e1',    T=300., bath=HOT1, eb=1e-6)
    add('d_rad32_e1',  T=300., bath=RAD32, eb=1e-6)
    add('d_rad16_e1',  T=300., bath=RAD16, eb=1e-6)
    add('d_nmass_e1',  T=300., bath=('nmass', [0, 1, -1, 2, -2]), eb=1e-6)
    # long free run at the energy used for the response test: does <q> turn around (H_lift)
    # or keep accelerating (H_flat)?
    add('d_cold_e100_long', T=400., bath=COLD, eb=1e-4)

    # ---------------- X3: chi per mode ----------------------------------------------------
    # (a) massless-branch radiation: the two power laws
    for (n, h) in ((8, 1.0), (16, 1.0), (32, 1.0), (4, 1.0),
                   (4, 0.5), (8, 0.5), (16, 0.5), (8, 0.25)):
        add(f'c_rad_n{n}_h{h}', h=h, bath=('nrad', [n, -n]), eb=1e-6, T=2000.)
    add('c_rad_n8_h1.0_amp', h=1.0, bath=('nrad', [8, -8]), eb=4e-6, T=2000.)
    add('c_rad_n8_h1.0_dt2', h=1.0, bath=('nrad', [8, -8]), eb=1e-6, T=2000., dt=0.025)
    add('c_rad_n8_h1.0_L2000', L=2000, h=1.0, bath=('nrad', [16, -16]), eb=1e-6, T=2000.)
    # (b) massive modes: the 1/gamma^2 curve (chi = 1 - gradient fraction).
    # pinned, so that the measurement of sigma/e is not contaminated by the collapse of <q>;
    # the unpinned twin below checks that the pin does not change sigma/e.
    for h in (1.0, 0.5, 0.25):
        for j in (0, 25, 50, 75, 100):
            add(f'c_chg_j{j}_h{h}', h=h, bath=('chg', [j, -j] if j else [0]), eb=1e-5, T=800.,
                pin=True)
    add('c_chg_j0_h1.0_amp', h=1.0, bath=('chg', [0]), eb=4e-5, T=800., pin=True)
    add('c_chg_j100_h1.0_amp', h=1.0, bath=('chg', [100, -100]), eb=4e-5, T=800., pin=True)
    add('c_chg_j0_h1.0_dt2', h=1.0, bath=('chg', [0]), eb=1e-5, T=800., dt=0.025, pin=True)
    add('c_chg_j0_h1.0_free', h=1.0, bath=('chg', [0]), eb=1e-7, T=800., pin=False)
    add('c_chg_j100_h1.0_free', h=1.0, bath=('chg', [100, -100]), eb=1e-7, T=800., pin=False)
    add('c_chg_j0_h1.0_L2000', L=2000, h=1.0, bath=('chg', [0]), eb=1e-5, T=800., pin=True)
    # (c) equal-energy hot box: localized packet, packet + radiation, packet + hot matter
    add('c_pack',      bath=('lump', (0, 40.)), eb=1e-5, T=800., pin=True)
    add('c_pack_rad',  bath=[('lump', (0, 40.)), ('nrad', [32, -32])], eb=1e-5, T=800.,
        split=(0.5, 0.5), pin=True)
    add('c_pack_hot',  bath=[('lump', (0, 40.)), ('chg', [100, -100])], eb=1e-5, T=800.,
        split=(0.5, 0.5), pin=True)
    add('c_rad_alone', bath=('nrad', [32, -32]), eb=0.5e-5, T=800., pin=True)
    add('c_pack_half', bath=('lump', (0, 40.)), eb=0.5e-5, T=800., pin=True)
    return C
