from sympy.abc import s
from sympy.physics.control.lti import TransferFunction
from sympy.physics.control.control_plots import bode_plot, pole_zero_plot
from sympy import I, pi
import cmath
import math

tf = TransferFunction(-25e8, (s + 5000) * (s + 100000), s)
# bode_plot(tf, freq_unit="rad/sec", phase_unit="deg")
resp_3k = tf.eval_frequency(3000*2*pi*I).evalf()
print(resp_3k, abs(resp_3k), math.degrees(cmath.phase(resp_3k)))
vc1 = TransferFunction(50000, 100000 + s, s)
vc1_resp_3k = vc1.eval_frequency(3000*2*pi*I).evalf()
print(vc1_resp_3k, abs(vc1_resp_3k), math.degrees(cmath.phase(vc1_resp_3k)))
