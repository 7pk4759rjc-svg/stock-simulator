# stock-simulator

# Stock Price Simulator

A Python script that simulates 100 possible future price paths for a stock over a single trading year (252 days) using random probability distributions. 

I built this as an introductory project to explore how quantitative finance uses randomness and statistics to model market risk.

Instead of trying to guess a single future price, the script generates random daily percentage returns based on a normal distribution (bell curve). It runs 100 separate simulations from the same £100 starting price and plots every path on a single chart to show the range of best-case, worst-case, and average outcomes.

<img width="1257" height="553" alt="image" src="https://github.com/user-attachments/assets/590ae565-d2a6-49b1-8025-2d0482a0da5b" />


At the end of the run, it outputs:
- The average final price across all 100 simulations
- The highest and lowest final prices
- The overall percentage of runs that finished in profit

Tools Used
- Python 3
- NumPy – for generating random normal distributions and calculating summary stats
- Matplotlib – for plotting all 100 price paths onto one graph

 How to Run It
1. Make sure you have `numpy` and `matplotlib` installed:
   
   pip install numpy matplotlib
   
3. Download `chart.py` and run it in your terminal or Python editor:
   
   python chart.py
   

What I Learned
* How to translate probability concepts (like standard deviation and normal distributions) into working Python code.
* How changing a stock's daily volatility dramatically widens the spread of possible outcomes.
* Why running more simulations makes the average result much more predictable (the Law of Large Numbers).

Next Steps
* Pull real historical stock data using `yfinance` instead of using a made-up starting price.
* Calculate Value at Risk (VaR) to see what the worst 5% of outcomes look like.
