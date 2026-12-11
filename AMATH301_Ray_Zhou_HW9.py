# AMATH 301 RAY ZHOU
import numpy as np
import pandas as pd
import scipy as scp

x = lambda t: (11 / 6) * (np.exp(- t /12) - np.exp(-t))
xdt = lambda t: (11 / 6) * ((-1/12) * np.exp(- t /12) + np.exp(-t))
xdt2 = lambda t: (11 / 6) * ((-1/12)**2 * np.exp(- t /12) - np.exp(-t))

A1 = xdt(1)

t = 4
tol = 1e-7
max_steps = 1000
for i in range(max_steps):
    if np.abs(xdt(t)) < tol:
        break
    t = t - xdt(t) / xdt2(t)
A2 = t

result = scp.optimize.minimize(lambda t: -x(t), 4, method="Nelder-Mead")
A3 = result.x[0]

max_steps = 2000
t = np.zeros(max_steps + 1)
t[0] = 4
tau = 0.1

for k in range(max_steps):
    dxdt = xdt(t[k])
    if np.max(np.abs(dxdt)) < tol:
        t = t[:(k + 1)]
        break
    t[k + 1] = t[k] + tau * dxdt  
A4 = t[-1]

def grad_f(x,y):
    dfdx = (np.sin(y) * np.exp((1 - np.cos(x))**2) * 2 * (1 - np.cos(x)) * np.sin(x)
        - np.sin(x) * np.exp((1 - np.sin(y))**2) 
        + (x - y) * 2)
    dfdy = (np.cos(y) * np.exp((1 - np.cos(x))**2)
        - np.cos(x) * np.exp((1 - np.sin(y))**2) * 2 * (1 - np.sin(y)) * np.cos(y)
        - (x - y) * 2)
    return dfdx, dfdy

tol = 1e-6
max_steps = 10000

def minimize_func(x0,y0,tau=0.002):
    x = np.zeros(max_steps + 1)
    x[0] = x0
    y = np.zeros(max_steps + 1)
    y[0] = y0

    for k in range(max_steps):
        dfdx, dfdy = grad_f(x[k], y[k])
        if np.max(np.abs([dfdx, dfdy])) < tol:
            x = x[:(k + 1)]
            y = y[:(k + 1)]
            break
        x[k + 1] = x[k] - tau * dfdx
        y[k + 1] = y[k] - tau * dfdy
    return np.array([x[-1],y[-1]]),x.size - 1

A5,A6 = minimize_func(3.3,-5,tau=0.002)
A7,A8 = minimize_func(3.2,-5,tau=0.01)
A9,A10 = minimize_func(3.2,-5,tau=0.002)
A11,A12 = minimize_func(5,-4,tau=0.08)

data = pd.read_csv("Motorcycle.csv")
x_raw = data["times"].to_numpy()
x = (x_raw - np.mean(x_raw)) / np.std(x_raw)
y_raw = data["accel"].to_numpy()
y = (y_raw - np.mean(y_raw)) / np.std(y_raw)
N = x.size

N_train = int(np.round(0.75 * N))
rng = np.random.default_rng(seed=8)
indices = rng.permutation(N)

x_train = x[indices[:N_train]]
x_test = x[indices[N_train:]]
y_train = y[indices[:N_train]]
y_test = y[indices[N_train:]]

A13 = x_train.copy()
A14 = y_test.copy()

def init_params(num_neurons):
    # The first num_neurons entries are a-values
    # The next num_neurons entries are m-values
    # The next num_neurons entries are b-values
    # The last entry is c
    rng = np.random.default_rng(seed=8)
    params = rng.normal(loc=0, scale=0.1, size=3 * num_neurons + 1)
    return params

def unpack_params(params):
    num_neurons = (params.size - 1) // 3
    a = params[:num_neurons]
    m = params[num_neurons:(2 * num_neurons)]
    b = params[(2 * num_neurons):(3 * num_neurons)]
    c = params[-1]
    return a, m, b, c

def g(x):
    return np.exp(-x**2)

def g_prime(x):
    return -2 * x * g(x)

def prediction(x, params,g=g):
    n = (params.size - 1) // 3
    a = params[:n]
    m = params[n:(2 * n)]
    b = params[(2 * n):(3 * n)]
    c = params[-1]
    yhat = c
    for i in range(n):
        yhat = yhat + a[i] * g(m[i] * x + b[i])
    return yhat

def ms_err(params, x_data=x_train, y_data=y_train,g=g):
    yhat = prediction(x_data, params,g=g)
    E = np.sum((yhat - y_data) ** 2) / x_data.size
    return E

params = np.array([-2, 0.5, 1, -0.5, -5, 0.2, -2, 2, -0.5, 1, 0.8, 0.2, 0.5])
A15 = ms_err(params)


def grad_ms(params, x_data=x_train, y_data=y_train, g=g):
    n = (params.size - 1) // 3
    a = params[:n]
    m = params[n:(2 * n)]
    b = params[(2 * n):(3 * n)]
    c = params[-1]
    yhat = prediction(x_data, params)

    grad = np.zeros(params.size)
    for i in range(n):
        # dEda_i
        grad[i] = (2 / x_data.size) * np.sum((yhat - y_data) * g(m[i] * x_data + b[i]))
        # dEdm_i
        grad[n + i] = (2 / x_data.size) * np.sum((yhat - y_data) * a[i] * g_prime(m[i] * x_data + b[i]) * x_data)
        # dEdb_i
        grad[2 * n + i] = (2 / x_data.size) * np.sum((yhat - y_data) * a[i] * g_prime(m[i] * x_data + b[i]))
    # dEdc
    grad[-1] = (2 / x_data.size) * np.sum(yhat - y_data)
    return grad

A16 = grad_ms(params).copy()

n=1
tau = 0.25
max_steps = 1000
tol = 1e-3

loss = np.zeros(max_steps + 1)
loss[0] = ms_err(params, x_test, y_test)

for k in range(max_steps):
    grad = grad_ms(params)
    if np.max(np.abs(grad)) < tol:
        break
    params = params - tau * grad

A17 = params.copy()

a = params[:n]
m = params[n:(2 * n)]
b = params[(2 * n):(3 * n)]
c = params[-1]
A18 = prediction(0.5, A17)

def ReLU(x):
    return np.maximum(0, x)

result = scp.optimize.minimize(
    ms_err, init_params(20), args=(x_train, y_train, ReLU),
    method="Nelder-Mead", options={"maxfev": 50000}
)

A19 = result.x.copy()
A20 = prediction(0.5, A19, g=ReLU)

def sig(x):
    return 1 / (1 + np.exp(-x))

result = scp.optimize.minimize(
    ms_err, init_params(5), args=(x_train, y_train, sig),
    method="Nelder-Mead", options={"maxfev": 50000}
)

A21 = result.x.copy()
A22 = prediction(0.5, A21, g=sig)

test_errors = []

for n in range(3, 8):
    if n == 5:
        fitted_params = A21
    else:
        result = scp.optimize.minimize(
            ms_err, init_params(n), args=(x_train, y_train, sig),
            method="Nelder-Mead", options={"maxfev": 50000}
        )
        fitted_params = result.x

    error = ms_err(fitted_params, x_test, y_test, g=sig)
    test_errors.append(error)

A23 = min(test_errors)

