from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi, exp
from sympy.plotting import PlotGrid
import cmath
import math
import matplotlib.pyplot as plt

H = TransferFunction(10**1.5 * s, (s + 10) * (s/1000 + 1), s)
pH = bode_plot(H, freq_unit="rad/sec", phase_unit="deg", show=False)
