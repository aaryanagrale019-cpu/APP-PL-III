import numpy as np
import pandas as pd

prices = np.array([15000, 25000, 35000, 45000, 20000, 55000, 30000, 40000])

print("Mean Price:", np.mean(prices))
print("Median Price:", np.median(prices))
print("Maximum Price:", np.max(prices))
print("Minimum Price:", np.min(prices))

mobiles = {
    'Mobile': ['Samsung', 'Redmi', 'iPhone', 'OnePlus',
               'Realme', 'Google Pixel', 'Vivo', 'Oppo'],
    'Price': prices
}

df = pd.DataFrame(mobiles)

print("\nMobile Records:")
print(df)

print("\nMobiles Costing More Than ₹30,000:")
print(df[df['Price'] > 30000])
