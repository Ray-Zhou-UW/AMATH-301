# # AMATH 301 RAY ZHOU
# import numpy as np
# import scipy as scp

# a = -3/4
# b = 1/2
# R0 = -1
# J0 = 4

# def f(t, v):
#     R = v[0]
#     J = v[1]
#     Rdt = b * R + J
#     Jdt = - R + a * J
#     return np.array([Rdt, Jdt])

# A1 = f(3, np.array([4, 1]))

# T = 20

# tspan = np.array([0, T])
# v0 = np.array([R0, J0])
# result = scp.integrate.solve_ivp(f, tspan, v0)
# A2 = result.y[0]
# A3 = result.y[1]

# t_eval = np.linspace(0, T, 101)
# result2 = scp.integrate.solve_ivp(f, tspan, v0, t_eval=t_eval)
# A4 = result2.y[0]
# A5 = result2.y[1]

# dt = 0.1
# N = int(np.round(T / dt))
# t = np.linspace(0, T, N + 1)
# R = np.zeros(N + 1)
# R[0] = R0
# J = np.zeros(N + 1)
# J[0] = J0

# for k in range(N):
#     R[k + 1] = R[k] + dt * (b * R[k] + J[k])
#     J[k + 1] = J[k] + dt * (- R[k] + a * J[k])

# A6 = R.copy()
# A7 = J.copy()

# for k in range(N):
#     R[k + 1] = (1.075 * R[k] + 0.1 * J[k]) / 1.03125
#     J[k + 1] = (J[k] - 0.1 * R[k + 1]) / 1.075

# A8 = R.copy()
# A9 = J.copy()

# def I(t):
#     return (5 + np.sin(np.pi * t / 10)) / 10
# A10 = I(1)

# a = 0.7
# b = 1
# tau = 12 

# u0 = 0.1
# w0 = 1

# def f(t,v):
#     u = v[0]
#     w = v[1]
#     udt = u - (u**3) / 3 - w + I(t)
#     wdt = (a + u - b * w) / tau
#     return np.array([udt, wdt])

# A11 = f(1, np.array([2, 3])) 

# dt = 0.1
# T = 100
# N = int(np.round(T / dt))
# t = np.linspace(0, T, N + 1)
# u = np.zeros(N + 1)
# u[0] = u0
# w = np.zeros(N + 1)
# w[0] = w0

# for k in range(N):
#     uhalf = u[k] + (dt / 2) * (u[k] - (u[k]**3) / 3 - w[k] + I(t[k]))
#     whalf = w[k] + (dt / 2) * (a + u[k] - b * w[k]) / tau
#     u[k+1] = u[k] + (dt) * (uhalf - (uhalf**3) / 3 - whalf + I(t[k] + dt / 2))
#     w[k+1] = w[k] + (dt) * (a + uhalf - b * whalf) / tau

# A12 = u.copy()

# t1 = t[(t >= 15) & (t <= 35)][np.argmax(A12[(t >= 15) & (t <= 35)])]
# t2 = t[(t >= 55) & (t <= 75)][np.argmax(A12[(t >= 55) & (t <= 75)])]
# A13 = t2 - t1

# b = 0.05
# g = 9.81
# L = 10
# omega = 2/3

# A = 0
# T = 200
# tspan = np.array([0, T])
# theta0 = 0
# thetadt0 = 1
# v0 = np.array([theta0, thetadt0])

# def f(t, v):
#     x = v[0]
#     y = v[1]
#     xp = y
#     yp = A * np.cos(omega * t) - b * y - (g / L) * np.sin(x)
#     return np.array([xp, yp])

# result = scp.integrate.solve_ivp(f, tspan, v0)
# A14 = result.y[0]

# A = 0.37
# result = scp.integrate.solve_ivp(f, tspan, v0)
# A15 = result.y[0]
