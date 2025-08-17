import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("datasets/amazon_cleaned.csv")

print("\n### Question 3: Distribution of Books Across Price Ranges")
plt.figure(figsize=(10, 6))
plt.hist(df['price'], bins=range(0, 70, 5), color='b', edgecolor='black')
plt.title('Distribution of Books by Price')
plt.xlabel('Price ($)')
plt.ylabel('Number of Books')
plt.show()