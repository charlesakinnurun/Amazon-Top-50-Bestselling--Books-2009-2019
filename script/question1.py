import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("datasets/amazon_cleaned.csv")

# Set a consistent style for the plots
plt.style.use("seaborn-v0_8-whitegrid")

# How has average price of books changed over the years
avg_price_by_year = df.groupby("year")["price"].mean()

# Display the result
print(avg_price_by_year)

# Plotting
plt.figure()
avg_price_by_year.plot(kind="line",marker="o",color="b")
plt.title("Average Book Price over the years")
plt.xlabel("Year")
plt.ylabel("Average Price")
plt.xticks(avg_price_by_year.index)
plt.show()