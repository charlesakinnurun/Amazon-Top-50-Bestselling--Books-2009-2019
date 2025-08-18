import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("datasets/amazon_cleaned.csv")

# Is there a relationship between a book's price and its user rating?
df = df[['price', 'user_rating']]
print(df)

# Plotting
plt.figure()
plt.scatter(df["price"],df["user_rating"],alpha=0.6,color="b")
plt.title("User Rating vs Price")
plt.xlabel("Price ($)")
plt.ylabel("User Rating")
plt.show()