import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller
import warnings
warnings.filterwarnings("ignore")
df = pd.read_csv('sales.csv')
df.columns = df.columns.str.strip()
df['date'] = pd.to_datetime(df['Order Date'])
df.set_index('date', inplace=True)
df = df.sort_index()
series = df['Total Profit'].resample('D').sum().fillna(0)
result = adfuller(series)
print(f'ADF Statistic: {result[0]:.3f}')
print(f'p-value: {result[1]:.3f}')
model = ARIMA(series, order=(5, 1, 0))
model_fit = model.fit()
forecast_steps = 30
forecast_output = model_fit.get_forecast(steps=forecast_steps)
forecast_means = forecast_output.predicted_mean
confidence_intervals = forecast_output.conf_int()
plt.figure(figsize=(12, 6))
plt.plot(series.tail(90), label='Actual Profit', color='blue', linewidth=2)
forecast_dates = pd.date_range(start=series.index[-1],
periods=forecast_steps+1, freq='D')[1:]
plt.plot(forecast_dates, forecast_means, label='Forecast', color='red',
linestyle='--')
plt.fill_between(forecast_dates,
confidence_intervals.iloc[:, 0],
confidence_intervals.iloc[:, 1],
color='pink', alpha=0.3, label='95% Confidence')
plt.title('Sales Profit Prediction - ARIMA Model')
plt.xlabel('Date')
plt.ylabel('Total Profit')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
print(forecast_means.head(7))