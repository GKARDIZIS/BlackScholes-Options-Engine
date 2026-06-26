# Black-Scholes-Merton Options Pricing Engine 

A purely quantitative Python module designed to evaluate the theoretical fair value of European Call and Put options, leveraging the classical Black-Scholes-Merton (1973) continuous-time stochastic model.

## The Quantitative Framework
In derivatives pricing, precision and speed are critical. This engine removes the need for clunky spreadsheet calculators by providing a scalable programmatic framework to:
- Price European Calls and Puts instantly.
- Calculate essential first-order and second-order derivative risk metrics (**The Greeks**: Delta, Gamma, Vega) for dynamic hedging and risk management.

## Tech Stack & Dependencies
The mathematics are handled via `numpy` (for logarithmic and exponential transformations) and `scipy.stats` (for cumulative distribution functions of the standard normal distribution).
```bash
pip install numpy scipy
