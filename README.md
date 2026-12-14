# bs-monte-carlo

Prices European options in Python three ways: the analytical Black-Scholes
formula, Monte Carlo simulation and a Cox-Ross-Rubinstein (CRR) binomial tree.
The Monte Carlo and tree prices are tested against Black-Scholes with pytest.

## What is implemented

### `pricing/black_scholes.py`
- `black_scholes_price`: Black-Scholes price of a European call or put.
- Test (`tests/test_black_scholes.py`): put-call parity, C − P = S − K·e^(−rT),
  holds to within 1e-6 for S = K = 100, T = 1, r = 5%, σ = 20%.

### `pricing/greeks.py`
- `delta`: analytic Black-Scholes delta, N(d1) for a call and N(d1) − 1 for a put.
- `fd_delta`: central finite difference of the Black-Scholes price with respect
  to S. The default step is h = 1e-4·S; another `h` can be passed.
- Test (`tests/test_greek.py`): `delta` matches `fd_delta` to a relative
  tolerance of 1e-5, for calls and puts at five parameter sets, both with the
  default step and with h = 0.01.

### `pricing/monte_carlo.py`
- `monte_carlo_simulation`: Monte Carlo price of a European call. It draws N
  terminal prices under geometric Brownian motion with drift r, averages the
  discounted payoffs, and returns the price and its standard error. An optional
  seed makes runs reproducible.
- `confidence_interval`: price ± z·SE; the default level is 95% (z ≈ 1.96).
- Tests (`tests/test_monte_carlo.py`):
  - with N = 1,000,000 and seed 42, the price is within 0.06 (about 4 standard
    errors) of Black-Scholes;
  - coverage: over 400 seeds with N = 10,000 each, the 95% interval contains
    the Black-Scholes price in 91–99% of the runs.

### `pricing/binomial_tree.py`
- `binomial_price`: CRR tree with N steps (u = e^(σ√Δt), d = 1/u) for a
  European call or put.
- Test (`tests/test_binomial_CRR.py`): with 1,000 steps, the call and put
  prices are within 0.01 of Black-Scholes.

## Result

One-year at-the-money call, S = K = 100, r = 5%, σ = 20%:

| Method                 | Price   |
|------------------------|---------|
| Black-Scholes          | 10.4506 |
| CRR tree, 1,000 steps  | 10.4486 |

## How to run

From the repository root:

```
pip install -r requirements.txt
python -m pytest
```

Tested with Python 3.12.

## Scope

Delta is the only Greek, and the Monte Carlo pricer prices calls only.
