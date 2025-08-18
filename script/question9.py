import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
df = pd.read_csv("datasets/amazon_cleaned.csv")

# What are the 10 top books with the most reviews
top_10_reviews = df.sort_values(by="reviews",ascending=False).head(10)
print(top_10_reviews)

# Plotting
plt.figure()
plt.barh(top_10_reviews["name"],top_10_reviews["reviews"],color="b")
plt.title("Top 10 Books with the most reviews")
plt.xlabel("Reviews")
plt.ylabel("Book Title")
plt.gca().invert_yaxis()
plt.show()