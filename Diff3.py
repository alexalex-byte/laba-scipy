import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

x = sp.Symbol('x')
y = sp.Function('y')(x)
sol = sp.dsolve(sp.Eq(y.diff(x), -2*y), y, ics={y.subs(x, 0): sp.sqrt(2)})

f = sp.lambdify(x, sol.rhs, 'numpy')
t = np.linspace(0, 10, 1000)
num = solve_ivp(lambda t, y: -2*y, (0, 10), [np.sqrt(2)], t_eval=t)

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.plot(t, f(t), label='sympy')
plt.plot(num.t, num.y[0], '--', label='scipy')
plt.legend()
plt.grid(True)

plt.subplot(1, 2, 2)
plt.plot(t, f(t) - num.y[0])
plt.title('Разность (sympy - scipy)')
plt.grid(True)

plt.tight_layout()
plt.savefig('diff.png')
plt.show()