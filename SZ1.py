import sympy as sp

lam, mu, rho = sp.symbols('lambda mu rho', real=True, positive=True)

M = sp.zeros(9, 9)

M[0,3]=-1/rho
M[1,4]=-1/rho
M[2,5]=-1/rho
M[3,0]=-(lam+2*mu)
M[4, 1]=-mu
M[5, 2]=-mu
M[6, 0]=-lam
M[8, 0]=-lam

eigenvals = M.eigenvals()

print("Собственные значения:")
for val, mult in eigenvals.items():
    simplified = sp.simplify(val)
    print(f"{simplified}  (кратность {mult})")