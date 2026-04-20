import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm
from statsmodels.regression.linear_model import OLS
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

goog_stock_Data = pd.read_csv('GOOG.csv', header=0, index_col=0)

# Plot stock price
goog_stock_Data['Adj Close'].plot()
plt.title("Google Adjusted Close Price")
plt.show()

# ACF Plot
plot_acf(goog_stock_Data['Adj Close'], alpha=0.05)
plt.title("ACF of Google Stock")
plt.show()

# PACF Plot
plot_pacf(goog_stock_Data['Adj Close'], alpha=0.05, method='ywm')
plt.title("PACF of Google Stock")
plt.show()