import numpy as np
import scipy.stats as si

class BlackScholesEngine:
    def __init__(self, S, K, T, r, sigma):
        """
        Initialize the Options Pricing Engine.
        S: Spot price of the underlying asset
        K: Strike price
        T: Time to maturity (in years)
        r: Risk-free interest rate (annualized)
        sigma: Volatility of the underlying asset
        """
        self.S = float(S)
        self.K = float(K)
        self.T = float(T)
        self.r = float(r)
        self.sigma = float(sigma)

    def _d1(self):
        """Calculate d1 probability factor"""
        return (np.log(self.S / self.K) + (self.r + 0.5 * self.sigma ** 2) * self.T) / (self.sigma * np.sqrt(self.T))

    def _d2(self):
        """Calculate d2 probability factor"""
        return self._d1() - self.sigma * np.sqrt(self.T)

    def call_price(self):
        """Calculate the theoretical price of a European Call Option"""
        d1, d2 = self._d1(), self._d2()
        price = (self.S * si.norm.cdf(d1, 0.0, 1.0) - 
                 self.K * np.exp(-self.r * self.T) * si.norm.cdf(d2, 0.0, 1.0))
        return price

    def put_price(self):
        """Calculate the theoretical price of a European Put Option"""
        d1, d2 = self._d1(), self._d2()
        price = (self.K * np.exp(-self.r * self.T) * si.norm.cdf(-d2, 0.0, 1.0) - 
                 self.S * si.norm.cdf(-d1, 0.0, 1.0))
        return price

    def calculate_greeks(self, option_type='call'):
        """Calculate first and second-order risk parameters (Greeks)"""
        d1 = self._d1()
        
        # Delta: Sensitivity to underlying asset's price
        delta = si.norm.cdf(d1) if option_type == 'call' else si.norm.cdf(d1) - 1
        
        # Gamma: Sensitivity of Delta to underlying's price (same for Call/Put)
        gamma = si.norm.pdf(d1) / (self.S * self.sigma * np.sqrt(self.T))
        
        # Vega: Sensitivity to volatility (same for Call/Put)
        vega = self.S * si.norm.pdf(d1) * np.sqrt(self.T)
        
        return {
            "Delta": round(delta, 4),
            "Gamma": round(gamma, 5),
            "Vega": round(vega, 4)
        }

if __name__ == "__main__":
    print("=== QUANTITATIVE DERIVATIVES PRICING INITIATED ===\n")
    
    # Scenario: Pricing a hypothetical option
    # Spot=$100, Strike=$105, 1 Year to Maturity, 5% Risk-Free Rate, 20% Volatility
    engine = BlackScholesEngine(S=100, K=105, T=1, r=0.05, sigma=0.2)
    
    print(f"Underlying Asset Price (Spot): ${engine.S}")
    print(f"Option Strike Price: ${engine.K}")
    print(f"Implied Volatility: {engine.sigma:.0%}\n")
    
    print(f"[+] European Call Option Theoretical Price: ${engine.call_price():.4f}")
    print(f"[+] European Put Option Theoretical Price:  ${engine.put_price():.4f}\n")
    
    print("[+] Call Option Risk Metrics (Greeks):")
    greeks = engine.calculate_greeks(option_type='call')
    for greek, value in greeks.items():
        print(f"   >> {greek}: {value}")
