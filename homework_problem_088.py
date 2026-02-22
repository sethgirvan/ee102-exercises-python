from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi, exp
from sympy.plotting import PlotGrid
import cmath
import math
import matplotlib.pyplot as plt

H = TransferFunction(s + 1, s**2 + s + 1, s)
pH = bode_plot(H, freq_unit="rad/sec", phase_unit="deg", show=False)
if pH is None:
    raise Exception("pH is None")
pH.savefig("/tmp/H.png")
G = TransferFunction(s + 3, s + 3.1, s) * H
pG = bode_plot(G, freq_unit="rad/sec", phase_unit="deg", color="r")
if pG is None:
    raise Exception("pG is None")
