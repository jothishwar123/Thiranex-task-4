import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("finance-charts-apple.csv")

# Display Basic Information
print("FIRST 5 RECORDS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATASET INFO")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove Missing Values
df.dropna(inplace=True)

# =====================================
# 1. Closing Price Trend
# =====================================

plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['AAPL.Close'])
plt.title("Apple Closing Price Trend")
plt.xlabel("Date")
plt.ylabel("Closing Price ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("closing_price_trend.png")
plt.show()

# =====================================
# 2. Trading Volume Trend
# =====================================

plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['AAPL.Volume'])
plt.title("Apple Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("volume_trend.png")
plt.show()

# =====================================
# 3. 20-Day Moving Average
# =====================================

df['Moving_Average_20'] = df['AAPL.Close'].rolling(window=20).mean()

plt.figure(figsize=(12,6))
plt.plot(df['Date'], df['AAPL.Close'], label='Close Price')
plt.plot(df['Date'], df['Moving_Average_20'], label='20-Day Moving Average')

plt.title("Close Price vs 20-Day Moving Average")
plt.xlabel("Date")
plt.ylabel("Price ($)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("moving_average.png")
plt.show()

# =====================================
# 4. Daily Return
# =====================================

df['Daily_Return'] = df['AAPL.Close'].pct_change()

plt.figure(figsize=(10,5))
sns.histplot(df['Daily_Return'].dropna(), bins=30, kde=True)

plt.title("Daily Return Distribution")
plt.xlabel("Daily Return")
plt.savefig("daily_return_distribution.png")
plt.show()

# =====================================
# 5. Correlation Heatmap
# =====================================

stock_data = df[
    [
        'AAPL.Open',
        'AAPL.High',
        'AAPL.Low',
        'AAPL.Close',
        'AAPL.Volume'
    ]
]

plt.figure(figsize=(8,6))

sns.heatmap(
    stock_data.corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Stock Data Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

# =====================================
# Insights
# =====================================

print("\nPROJECT COMPLETED SUCCESSFULLY")

print("\nKEY FINDINGS:")
print("1. Apple stock prices generally increased over time.")
print("2. Trading volume fluctuated during market activity.")
print("3. Moving averages helped identify long-term trends.")
print("4. Open, High, Low and Close prices are strongly correlated.")
print("5. Daily return analysis helps understand stock volatility.")