# Market Multiverse: Monte Carlo Methods in Quantitative Finance

A computational study of stochastic stock-price modelling, Monte Carlo simulation, European derivatives pricing and variance reduction techniques.

## 1. Geometric Brownian Motion

Stock-price dynamics are modelled using Geometric Brownian Motion (GBM):

$$
dS_t=\mu S_t\,dt+\sigma S_t\,dW_t
$$

where:
- \(S_t\): stock price at time \(t\)
- \(\mu\): annual drift
- \(\sigma\): annual volatility
- \(W_t\): standard Brownian motion

The exact discrete-time simulation equation is:

$$
S_{t+\Delta t}=S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+\sigma\sqrt{\Delta t}Z
\right]
$$

where \(Z\sim N(0,1)\).

The implementation generates thousands of possible stock-price trajectories using reproducible random number generation.

## 2. Monte Carlo Simulation and Probability Analytics

The simulation investigates the distribution of terminal stock prices across \(N\) simulated paths.

$$
S_T^{(1)},S_T^{(2)},\ldots,S_T^{(N)}
$$

The analysis includes:

- Mean and median terminal prices.
- 5th and 95th percentile estimates.
- Probability of negative returns.
- Probability of falling below specified price thresholds.
- Probability of exceeding specified price thresholds.
- Terminal-price distribution visualizations.

Value at Risk (VaR) and Conditional Value at Risk (CVaR) are estimated from simulated returns.

Let \(L=-R\) denote losses:

$$
VaR_\alpha=Q_\alpha(L)
$$

$$
CVaR_\alpha=
E[L\mid L\geq VaR_\alpha]
$$

## 3. European Option Pricing

European call and put options are priced using risk-neutral Monte Carlo simulation.

Under the risk-neutral measure:

$$
dS_t=(r-q)S_t\,dt+\sigma S_t\,dW_t^{\mathbb Q}
$$

The terminal stock price is:

$$
S_T=S_0\exp\left[
\left(r-q-\frac{\sigma^2}{2}\right)T
+\sigma\sqrt{T}Z
\right]
$$

European call and put payoffs are:

$$
C_T=\max(S_T-K,0)
$$

$$
P_T=\max(K-S_T,0)
$$

The Monte Carlo estimators are:

$$
\hat C=e^{-rT}\frac{1}{N}
\sum_{i=1}^{N}\max(S_T^{(i)}-K,0)
$$

$$
\hat P=e^{-rT}\frac{1}{N}
\sum_{i=1}^{N}\max(K-S_T^{(i)},0)
$$

Here, \(r\) is the risk-free rate, \(q\) is the dividend yield and \(K\) is the strike price.

## 4. Black–Scholes Analytical Benchmark

Monte Carlo estimates are compared against the Black–Scholes analytical solution.

Define:

$$
d_1=
\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}
{\sigma\sqrt T}
$$

$$
d_2=d_1-\sigma\sqrt T
$$

European call price:

$$
C=S_0e^{-qT}\Phi(d_1)
-Ke^{-rT}\Phi(d_2)
$$

European put price:

$$
P=Ke^{-rT}\Phi(-d_2)
-S_0e^{-qT}\Phi(-d_1)
$$

where \(\Phi\) denotes the standard normal cumulative distribution function.

## 5. Monte Carlo Convergence

The Monte Carlo estimator has standard error:

$$
SE(\hat V)=\frac{s_X}{\sqrt N}
$$

where \(s_X\) is the sample standard deviation of discounted simulated payoffs.

An approximate 95% confidence interval is:

$$
\hat V\pm1.96\,SE(\hat V)
$$

The project investigates how pricing estimates and confidence intervals change as the number of simulations increases.

## 6. Variance Reduction: Antithetic Variates

For every simulated normal random variable \(Z_i\), an antithetic counterpart \(-Z_i\) is generated.

The paired estimator is:

$$
\hat V_{\text{anti}}=
\frac{e^{-rT}}{M}
\sum_{i=1}^{M}
\frac{g(S_T(Z_i))+g(S_T(-Z_i))}{2}
$$

where \(M\) is the number of independent pairs.

Standard errors are calculated across paired discounted payoffs.

The experiment compares plain Monte Carlo and antithetic estimation using the same total number of simulated paths.

## 7. Volatility Stress Testing

Three hypothetical volatility environments are investigated:

| Scenario | Annual Volatility |
|---|---:|
| Calm | 10% |
| Normal | 25% |
| Extreme | 60% |

The experiments compare terminal-price distributions, percentile ranges, downside probabilities and option prices.

The stress scenarios use constant-volatility GBM assumptions rather than an empirically calibrated crisis model.

## 8. Implementation

| Module | Functionality |
|---|---|
| `simulation.py` | GBM stock-price and terminal-price simulation |
| `option_pricing.py` | Monte Carlo and Black–Scholes pricing |
| `analytics.py` | Terminal-price statistics, VaR and CVaR |
| `variance_reduction.py` | Antithetic variates |

### Technology

Python, NumPy, Pandas, SciPy, Matplotlib, Jupyter and pytest.

## 9. Project Structure

```text
monte-carlo-finance/
├── src/
│   └── monte_carlo_finance/
│       ├── __init__.py
│       ├── simulation.py
│       ├── option_pricing.py
│       ├── analytics.py
│       └── variance_reduction.py
├── notebooks/
│   └── 01_gbm_simulation.ipynb
├── results/
│   ├── simulation charts
│   ├── option pricing comparisons
│   └── risk and convergence outputs
├── tests/
│   └── test_monte_carlo_finance.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 10. Reproducibility

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```
# Market Multiverse: Monte Carlo Methods in Quantitative Finance

A computational study of stochastic stock-price modelling, Monte Carlo simulation, European derivatives pricing and variance reduction techniques.

## 1. Geometric Brownian Motion

Stock-price dynamics are modelled using Geometric Brownian Motion (GBM):

$$
dS_t=\mu S_t\,dt+\sigma S_t\,dW_t
$$

where:
- \(S_t\): stock price at time \(t\)
- \(\mu\): annual drift
- \(\sigma\): annual volatility
- \(W_t\): standard Brownian motion

The exact discrete-time simulation equation is:

$$
S_{t+\Delta t}=S_t\exp\left[
\left(\mu-\frac{\sigma^2}{2}\right)\Delta t
+\sigma\sqrt{\Delta t}Z
\right]
$$

where \(Z\sim N(0,1)\).

The implementation generates thousands of possible stock-price trajectories using reproducible random number generation.

## 2. Monte Carlo Simulation and Probability Analytics

The simulation investigates the distribution of terminal stock prices across \(N\) simulated paths.

$$
S_T^{(1)},S_T^{(2)},\ldots,S_T^{(N)}
$$

The analysis includes:

- Mean and median terminal prices.
- 5th and 95th percentile estimates.
- Probability of negative returns.
- Probability of falling below specified price thresholds.
- Probability of exceeding specified price thresholds.
- Terminal-price distribution visualizations.

Value at Risk (VaR) and Conditional Value at Risk (CVaR) are estimated from simulated returns.

Let \(L=-R\) denote losses:

$$
VaR_\alpha=Q_\alpha(L)
$$

$$
CVaR_\alpha=
E[L\mid L\geq VaR_\alpha]
$$

## 3. European Option Pricing

European call and put options are priced using risk-neutral Monte Carlo simulation.

Under the risk-neutral measure:

$$
dS_t=(r-q)S_t\,dt+\sigma S_t\,dW_t^{\mathbb Q}
$$

The terminal stock price is:

$$
S_T=S_0\exp\left[
\left(r-q-\frac{\sigma^2}{2}\right)T
+\sigma\sqrt{T}Z
\right]
$$

European call and put payoffs are:

$$
C_T=\max(S_T-K,0)
$$

$$
P_T=\max(K-S_T,0)
$$

The Monte Carlo estimators are:

$$
\hat C=e^{-rT}\frac{1}{N}
\sum_{i=1}^{N}\max(S_T^{(i)}-K,0)
$$

$$
\hat P=e^{-rT}\frac{1}{N}
\sum_{i=1}^{N}\max(K-S_T^{(i)},0)
$$

Here, \(r\) is the risk-free rate, \(q\) is the dividend yield and \(K\) is the strike price.

## 4. Black–Scholes Analytical Benchmark

Monte Carlo estimates are compared against the Black–Scholes analytical solution.

Define:

$$
d_1=
\frac{\ln(S_0/K)+(r-q+\sigma^2/2)T}
{\sigma\sqrt T}
$$

$$
d_2=d_1-\sigma\sqrt T
$$

European call price:

$$
C=S_0e^{-qT}\Phi(d_1)
-Ke^{-rT}\Phi(d_2)
$$

European put price:

$$
P=Ke^{-rT}\Phi(-d_2)
-S_0e^{-qT}\Phi(-d_1)
$$

where \(\Phi\) denotes the standard normal cumulative distribution function.

## 5. Monte Carlo Convergence

The Monte Carlo estimator has standard error:

$$
SE(\hat V)=\frac{s_X}{\sqrt N}
$$

where \(s_X\) is the sample standard deviation of discounted simulated payoffs.

An approximate 95% confidence interval is:

$$
\hat V\pm1.96\,SE(\hat V)
$$

The project investigates how pricing estimates and confidence intervals change as the number of simulations increases.

## 6. Variance Reduction: Antithetic Variates

For every simulated normal random variable \(Z_i\), an antithetic counterpart \(-Z_i\) is generated.

The paired estimator is:

$$
\hat V_{\text{anti}}=
\frac{e^{-rT}}{M}
\sum_{i=1}^{M}
\frac{g(S_T(Z_i))+g(S_T(-Z_i))}{2}
$$

where \(M\) is the number of independent pairs.

Standard errors are calculated across paired discounted payoffs.

The experiment compares plain Monte Carlo and antithetic estimation using the same total number of simulated paths.

## 7. Volatility Stress Testing

Three hypothetical volatility environments are investigated:

| Scenario | Annual Volatility |
|---|---:|
| Calm | 10% |
| Normal | 25% |
| Extreme | 60% |

The experiments compare terminal-price distributions, percentile ranges, downside probabilities and option prices.

The stress scenarios use constant-volatility GBM assumptions rather than an empirically calibrated crisis model.

## 8. Implementation

| Module | Functionality |
|---|---|
| `simulation.py` | GBM stock-price and terminal-price simulation |
| `option_pricing.py` | Monte Carlo and Black–Scholes pricing |
| `analytics.py` | Terminal-price statistics, VaR and CVaR |
| `variance_reduction.py` | Antithetic variates |

### Technology

Python, NumPy, Pandas, SciPy, Matplotlib, Jupyter and pytest.

## 9. Project Structure

```text
monte-carlo-finance/
├── src/
│   └── monte_carlo_finance/
│       ├── __init__.py
│       ├── simulation.py
│       ├── option_pricing.py
│       ├── analytics.py
│       └── variance_reduction.py
├── notebooks/
│   └── 01_gbm_simulation.ipynb
├── results/
│   ├── simulation charts
│   ├── option pricing comparisons
│   └── risk and convergence outputs
├── tests/
│   └── test_monte_carlo_finance.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 10. Reproducibility

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Launch Jupyter:

```bash
jupyter notebook
```

Open `notebooks/01_gbm_simulation.ipynb`.

Run automated tests:

```bash
PYTHONPATH=src pytest -v
```

The test suite covers GBM simulation, reproducibility, option pricing, put-call parity, terminal analytics, VaR/CVaR and antithetic estimation.

## 11. Limitations and Future Work

The current implementation assumes constant drift and volatility, continuous trading and normally distributed Brownian shocks. It does not fully model jumps, stochastic volatility, transaction costs or early exercise.

Future extensions include:
- Heston stochastic volatility modelling.
- Jump-diffusion processes.
- More variance-reduction techniques.
- American option pricing.
- Implied volatility analysis.
- Interactive simulation dashboard.

*This project is intended for educational and quantitative research purposes. Simulated outcomes are model-dependent and are not predictions of actual market performance.*
