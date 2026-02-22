from sympy.abc import k, s, t
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import roots, inverse_laplace_transform, plot

numer = -(s + 1) * (2*s + 1)
denom = 2*s**3 + 3*s**2 + s + k
tf = numer / denom
for kval in [0, 0.01, 0.2, 1.0, 2.0]:
    print(f"k = {kval}: {roots(denom.subs(k, kval))}")
    step_resp = inverse_laplace_transform(tf.subs(k, kval) / s, s, t)
    plot(step_resp, (t, 0, 20))
    negative_impulse_resp = inverse_laplace_transform(-tf.subs(k, kval), s, t)
