import pandas as pd
import numpy as np

def analyze_token_risk(prices):
   
    df = pd.DataFrame(prices, columns=['price'])
    df['log_return'] = np.log(df['price'] / df['price'].shift(1))
  
    volatility = df['log_return'].std() * np.sqrt(365)
    return f"Calculated Risk/Volatility: {volatility:.4f}"

print("Web3 Math Engine Loaded.")
