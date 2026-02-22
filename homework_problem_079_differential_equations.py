from sympy import *
from sympy.abc import t
from sympy.solvers.ode.systems import dsolve_system

vc1 = Function('vc1')
vout = Function('vout')

vin = cos(t)

eqs = [
    Eq(vc1(t).diff(t), 50000*vin - 100000*vc1(t)),
    Eq(vout(t).diff(t), 5000*vout(t) - 50000*vc1(t))
]
solutions = dsolve_system(eqs)
solutions = [simplify(eq) for eq in solutions[0]]
print(solutions)
