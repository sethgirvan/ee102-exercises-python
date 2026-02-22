from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi
import cmath
import math

tf = TransferFunction(1 - s, (1 + s) * (1 + 2*s), s)
bode_plot(tf, freq_unit="rad/sec", phase_unit="deg")
