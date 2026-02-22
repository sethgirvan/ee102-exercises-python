from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi, exp, sqrt
import cmath
import math

tf = TransferFunction(10**(11/20) * ((s + 50*pi/sqrt(2))**2 + 4000000*pi**2),
                      (s + 50*pi*sqrt(2))**2 + 4000000*pi**2, s)
bode_plot(tf, freq_unit="rad/sec", phase_unit="deg")
