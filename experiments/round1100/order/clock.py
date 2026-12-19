"""A causal clock for an ordered stream of local complex vectors."""
import numpy as np

class Clock:
    def __init__(self, omega):
        if not np.isfinite(omega) or omega<=0:
            raise ValueError("expected positive calibration frequency")
        self.omega=float(omega)
        self.phase=0.
        self.anchor=None

    def receive(self, packet):
        packet=np.asarray(packet)
        amplitude=np.linalg.norm(packet)
        if not np.isfinite(amplitude) or amplitude<=0:
            raise ValueError("packet must have nonzero finite norm")
        if self.anchor is None:
            self.anchor=packet/amplitude
            self.initial=amplitude
            self.previous=1.+0.j
            return 0.,1.,1.
        z=np.vdot(self.anchor,packet)/amplitude
        if abs(z)==0:
            raise ValueError("vanishing projection")
        self.phase+=np.angle(z*self.previous.conjugate())%(2*np.pi)
        self.previous=z
        return self.phase/self.omega,amplitude/self.initial,abs(z)
