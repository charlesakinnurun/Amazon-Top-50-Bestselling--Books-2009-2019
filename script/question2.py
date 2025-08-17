import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("datasets/amazon_cleaned.csv")

# Distribution of User Ratings
rating_counts = df["user_rating"].value_counts().sort_index()
print(rating_counts)

# Plotting
plt.figure(figsize=(10,6))
rating_counts.plot(kind="bar",color="b")
plt.title("Distribution of User Ratings")
plt.xlabel("User Rating")
plt.ylabel("Number of Books")
plt.xticks(rotation=0)
plt.show()