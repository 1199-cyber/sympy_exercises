import sympy as sp

# Task 1
m1, v1 = sp.symbols('m v')
E = m1 * v1**2
print("The symbolic expression for kinetic energy is:")
print(E)

# Task 2
print("\n")
values = {m1: 1200, v1: 25}
E_substituted = E.subs(values)
E_numeric = E_substituted.evalf()
print("After substitution:", E_substituted)
print("Numeric result:", E_numeric)

#Task 3
print("\n")
A, B = sp.symbols('A B')
expr = (A + B) - (A**2 + 2*A*B)
print("Original expression:")
print(expr)
expanded_expr = sp.expand(expr)
print("\nExpanded expression:")
print(expanded_expr)
simplified_expr = sp.simplify(expr)
print("\nSimplified expression:")
print(simplified_expr)

#Task 4
print("\n")
x = sp.symbols('x')
expr = x**2 - 25
print("Original expression:")
print(expr)
factored_expr = sp.factor(expr)
print("\nFactored expression:")
print(factored_expr)

#Task 5
print("\n")
s1, v2, t1 = sp.symbols('s v t')
equation = sp.Eq(s1, v2 * t1)
print("Equation:")
print(equation)
solution_t = sp.solve(equation, t1)
print("\nSolution for t:")
print(solution_t)
values = {s1: 150, v2: 75}
t_value = solution_t[0].subs(values)
print("\nTime after substitution:")
print(t_value)
t_numeric = t_value.evalf()
print("\nNumeric result (hours):")
print(t_numeric)

#Task 6
print("\n")
t2 = sp.symbols('t')
h = -5*t2**2 + 20*t2
print("Height function:")
print(h)
solutions = sp.solve(h, t2)
print("\nTimes when height is 0:")
print(solutions)

#Task 7
print("\n")
s2, t2 = sp.symbols('s t') 
eq1 = sp.Eq(3*s2 + 2*t2, 44)
eq2 = sp.Eq(2*s2 + 5*t2, 46)
solution = sp.solve((eq1, eq2), (s2, t2))
print("Solution:")
print(solution)

#Task 8
print("\n")
U, R, I = sp.symbols('U R I')
equation = sp.Eq(U, R * I)
print("Ohm's law equation:")
print(equation)
R_solution = sp.solve(equation, R)
print("\nExpression for R:")
print(R_solution)
I_solution = sp.solve(equation, I)
print("\nExpression for I:")
print(I_solution)

#Task 9
P, m2, v3 = sp.symbols('P m V')
P_expr = m2 / v3
print("\nFormula for density: ")
print(P_expr)
equation = sp.Eq(P, P_expr)
M = sp.solve(equation, m2)[0]
values = {P: 7800, v3: 0.002}
M_substituted = M.subs(values)
M_numeric = M_substituted.evalf()
print("Result for set values: ")
print(M_numeric)

# Task 10
p, q = sp.symbols('p q')
expr = (p + q)**3
print("\nOriginal expression:")
print(expr)
expanded_expr = sp.expand(expr)
print("Expanded expression:")
print(expanded_expr)



