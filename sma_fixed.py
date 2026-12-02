import subprocess
import sys

try:
    import yfinance as yf
except ModuleNotFoundError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "yfinance"])
    import yfinance as yf

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import date
import warnings

warnings.filterwarnings("ignore")

# Example usage:
# data = yf.download("AAPL", start="2024-01-01", end="2024-12-31")
# close = data["Close"]
# sma_20 = close.rolling(window=20).mean()
# plt.plot(close)
# plt.plot(sma_20, label="20-day SMA")
# plt.legend()
# plt.show()
