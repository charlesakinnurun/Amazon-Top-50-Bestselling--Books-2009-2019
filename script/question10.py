import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned data
df = pd.read_csv("datasets/amazon_cleaned.csv")

# Annual Publication Count by Genre
genre_counts_by_year = df.groupby(["year","genre"]).size().unstack(fill_value=0)
genre_counts_by_year.plot(kind="bar",stacked=True,figsize=(12,8),color=["blue","darkblue"])
plt.title("Number of Fiction and Non Fiction Books Published Each year")
plt.xlabel("year")
plt.ylabel("Number of Books")
plt.xticks(rotation=45)
plt.legend(title="Genre")
plt.show()