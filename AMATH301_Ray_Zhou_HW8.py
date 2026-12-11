# # AMATH 301 RAY ZHOU
# import numpy as np  
# import pandas as pd
# import scipy as scp

# data = pd.read_csv("seattle_tides.csv")
# times = data["DateTime"].to_numpy(dtype="datetime64")
# t = (times - np.datetime64("2026-12-18T00:00")) / np.timedelta64(1, "D")
# y = data["Pred"].to_numpy()

# A1 = t[np.argmin(y)]
# A2 = np.max(y)

# A3 = np.interp(25-18, t, y)

# spline = scp.interpolate.CubicSpline(t, y)
# A4 = spline(32.5-18)

# a = 1
# b = 2.84
# max_steps = 1000
# tol = 1e-8
# for k in range(max_steps):
#     x = (a + b) / 2
#     if np.abs(spline(x) + 1) < tol:
#         break
#     if spline(x) + 1 > 0:
#         a = x
#     else:
#         b = x
# A5 = x

# def v(t): return np.where(spline(t) <= -1, 1, 0)

# arr1 = np.linspace(np.min(t), np.max(t), 1000000)
# A6 = np.trapezoid(v(arr1),x=arr1)

# def hdt(t,h):
#     return np.sign(spline(t)-h)*np.sqrt(np.abs(spline(t)-h))

# h0 = spline(t[0])
# result = scp.integrate.solve_ivp(hdt, np.array([t[0], t[-1]]), np.array([h0]))
# A7 = result.y[0, -1]

# data = pd.read_csv("CO2_Data.csv")
# t = data["years after 1958"].to_numpy()
# y = data["CO2 average"].to_numpy()

# coeffs = np.polyfit(t,y,1)
# m = coeffs[0]
# b = coeffs[1]
# A8 = coeffs

# linappox = lambda x: m * x + b
# A9 = linappox(72 + 2/12)

# A10 = np.sqrt((1 / t.size) * np.sum((linappox(t) - y) ** 2))

# coeffs = np.polyfit(t,y,2)
# y_plot = np.polyval(coeffs, t)
# A11 = y_plot.copy()

# A12 = np.polyval(coeffs, 72 + 2/12)

# A13 = np.sqrt((1 / t.size) * np.sum((y_plot - y) ** 2))

# def rms_err(coeffs):
#     a = coeffs[0]
#     b = coeffs[1]
#     r = coeffs[2]
#     appox = lambda t: a + b * np.exp(r*t)
#     E = np.sqrt(np.mean((appox(t) - y) ** 2))
#     return E

# x0 = np.array([280,40,0.15])
# result = scp.optimize.minimize(rms_err,x0,method="Nelder-Mead")

# A14 = result.x
# A15 = result.fun

# def rms_err(coeffs):
#     a = coeffs[0]
#     b = coeffs[1]
#     r = coeffs[2]
#     c = coeffs[3]
#     d = coeffs[4]
#     e = coeffs[5]
#     appox = lambda t: a + b * np.exp(r*t) + c * np.sin(d*(t-e))
#     E = np.sqrt(np.mean((appox(t) - y) ** 2))
#     return E

# x0 = np.array([*A14,5,6,0])
# result = scp.optimize.minimize(rms_err, x0, method="Nelder-Mead", options={"maxfev": 5000})

# A16 = result.x
# A17 = result.fun



