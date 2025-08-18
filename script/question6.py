import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
df = pd.read_csv("datasets/amazon_cleaned.csv")

# Top 5 Highest Rated Books by Genre
top_fiction = df[df["genre"] == "Fiction"].sort_values(by="user_rating",ascending=False).head(5)
top_non_ficion = df[df["genre"] == "Non Fiction"].sort_values(by="user_rating",ascending=False).head(5)
print(top_fiction)
print(top_non_ficion)

# Plotting
fig, ax = plt.subplots(1,2,figsize=(16,8))

# Plot for Fiction
ax[0].barh(top_fiction["name"],top_fiction["user_rating"],color="b")
ax[0].set_title("Top 5 Highest-Rated Fiction Books")
ax[0].set_xlabel("User Rating")
ax[0].set_ylabel("Book Title")
#ax[0].set_xlim(4.7,5.0)

# Plot for Non Fiction
ax[1].barh(top_non_ficion["name"],top_non_ficion["user_rating"],color="b")
ax[1].set_title("Top 5 Highest-Rated Non-Fiction Books")
ax[1].set_xlabel("User Rating")
ax[1].set_ylabel("Book Title")
ax[1].set_xlim(4.7,5.0)


plt.tight_layout()
plt.show()