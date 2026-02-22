from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot

tf = TransferFunction(s**2 - 0.1*s + 4, s**2 + 0.1*s + 1, s)
pole_zero_plot(tf)
bode_plot(tf, freq_unit="Hz", phase_unit="deg")
