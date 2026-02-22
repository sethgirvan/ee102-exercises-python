from sympy.abc import v
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import plot_implicit, symbols, Eq, tanh, lambdify
from scipy.optimize import fsolve

Vt = .026
vout = symbols("vout")
feedback_zero = vout - tanh((v - .25*vout)/(2*Vt))
equation = Eq(feedback_zero, 0)
plot_implicit(equation, (v, -1, 1), (vout, -1, 1))

feedback_zero_pt2v = feedback_zero.subs(v, 0.2)
vout_pt2v = fsolve(lambdify(vout, feedback_zero_pt2v), 0.2)
print(vout_pt2v)
