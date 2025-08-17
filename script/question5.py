import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("datasets/amazon_cleaned.csv")

# How many books did each of the top 10 authors publish
top_10_authors = df["author"].value_counts().head(10).sort_values()

# Plotting
plt.figure(figsize=(12,8))
top_10_authors.plot(kind="barh",color="b")
plt.title("Top Authors by Number of Books Published")
plt.xlabel("Number")
plt.ylabel("Author")
plt.show()