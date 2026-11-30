import matplotlib.pyplot as plt
import numpy as np


starting_price = 100.0  
days = 252
simulations = 100  
average_daily_return = 0.00170  
daily_volatility = 0.05


final_prices = []


for i in range(simulations):
  prices = [starting_price]

  
  daily_returns = np.random.normal(
      average_daily_return, daily_volatility, days
  )

  
  for r in daily_returns:
    next_price = prices[-1] * (1 + r)
    prices.append(next_price)

  
  final_prices.append(prices[-1])
  plt.plot(prices, linewidth=1, alpha=0.6)


average_end = np.mean(final_prices)
highest_end = np.max(final_prices)
lowest_end = np.min(final_prices)
profitable_runs = sum(1 for p in final_prices if p > starting_price)

print(f"Starting Price: £{starting_price:.2f}")
print(f"Average Final Price: £{average_end:.2f}")
print(f"Highest Final Price: £{highest_end:.2f}")
print(f"Lowest Final Price: £{lowest_end:.2f}")
print(
    f"Chance of making a profit: {profitable_runs}% ({profitable_runs} out of"
    f" {simulations})"
)

plt.title("Simulation: 100 Possible Stock Prices")
plt.xlabel("Trading Days")
plt.ylabel("Stock Price (£)")
plt.axhline(starting_price, color="black", linestyle="--", label="Start Price")
plt.grid(True, alpha=0.3)
plt.show()
