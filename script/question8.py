import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
df = pd.read_csv("datasets/amazon_cleaned.csv")

# How does the number of reviews relate to a book's user rating
df = df[["reviews","user_rating"]]
print(df)

# Plotting
plt.figure()
plt.scatter(df["reviews"],df["user_rating"],color="b",alpha=0.6)
plt.title("User Rating vs Number of Reviews")
plt.xlabel("Number of Reviews")
plt.ylabel("User Rating")
plt.show()