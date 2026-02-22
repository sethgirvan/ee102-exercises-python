from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi, exp
import cmath
import math

# Not working, get error:
#   NotImplementedError: Time delay terms are not supported.
tf = TransferFunction(100 * (exp(-.0002*s) - exp(.0003*s)) / s, s, s)
bode_plot(tf, freq_unit="rad/sec", phase_unit="deg")
