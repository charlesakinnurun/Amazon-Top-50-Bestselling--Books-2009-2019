from turtle import color
from matplotlib import axis
import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
df = pd.read_csv("datasets/amazon_cleaned.csv")

# How does the average prices and ratings compare between "Fiction" and "Non-Fiction" genres
print("Comparison of Genres (Price and Rating)")
avg_metrics_by_genre = df.groupby("genre")[["price","user_rating"]].mean()
print(avg_metrics_by_genre)
fig, ax = plt.subplots(1,2,figsize=(14,6))
avg_metrics_by_genre["price"].plot(kind="bar",ax=ax[0],color=["blue","darkblue"])
ax[0].set_title("Average Price by Genre")
ax[0].set_ylabel("Average Price ($)")
ax[0].set_xlabel("Genre")
ax[0].tick_params(axis="x",rotation=0)

avg_metrics_by_genre["user_rating"].plot(kind="bar",ax=ax[1],color=["blue","darkblue"])
ax[1].set_title("Average Rating by Genre")
ax[1].set_xlabel("Genre")
ax[1].set_xlabel("Average Rating")
ax[1].tick_params(axis="x",rotation=0)
plt.tight_layout()
plt.show()