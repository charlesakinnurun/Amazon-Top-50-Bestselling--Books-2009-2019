### Data Cleaning and Preprocessing
```python
import pandas as pd

# Load the dataset
df = pd.read_csv("datasets/amazon.csv")

# Display the head and info
print(df.head())
print(df.info())

# Check for duplicate rows in the dataframe
num_duplicates = df.duplicated().sum()
print(f"Number of duplicates rows: {num_duplicates}")

# Check for null values
missing_values = df.isnull().sum()
print(f"Number of missing values {missing_values}")

# Drop the duplicates rows
df = df.drop_duplicates()

# Print the number of rows after removing duplicates
num_rows_after_removal = len(df)
print(f"Number of rows after removing duplicates: {num_rows_after_removal}")

# Rename the column for consistency
df.rename(columns={
    "Name":"name",
    "Author":"author",
    "User Rating":"user_rating",
    "Reviews":"reviews",
    "Price":"price",
    "Year":"year",
    "Genre":"genre"
},inplace=True)

# Save the cleaned data
df.to_csv("datasets/amazon_cleaned.csv",index=False)
print("Saved Successfully")
```
### Analysis
1. How has the average price of books changed over the years
2. What is the distribution of User Ratings
3. What is the distribution of books across different price ranges
4. How do the average prices and ratings compare between "Fiction" and "Non-Fiction"
5. How many books did each of the 10 top 10 authors publish
6. Which are the top 5 highest rated books in each genre
7. Is there a relationship between a book's price and its user rating
8. How does the number of reviews relate to a book's user rating
9. What are the 10 top books with the most reviews
10. How many "Fiction" versus "Non-Fiction" books were published in each year

#### How has the average price of books changed over the years
```python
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
```
![question1](/assets/question1.png)


#### What is the distribution of User Ratings
```python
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
```
![question2](/assets/question2.png)


#### What is the distribution of books across different price ranges
```python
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
```
![question3](/assets/question3.png)

#### How do the average prices and ratings compare between "Fiction" and "Non-Fiction"
```python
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
```
![question4](/assets/question4.png)

#### How many books did each of the 10 top 10 authors publish
```python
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
```
![question5](/assets/question5.png)

#### Which are the top 5 highest rated books in each genre
```python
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
```
![question6](/assets/question6.png)

#### Is there a relationship between a book's price and its user rating
```python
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
```
![queston7](/assets/question7.png)

#### How does the number of reviews relate to a book's user rating
```python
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
```
![question8](/assets/question8.png)

#### What are the 10 top books with the most reviews
```python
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
```
![question9](/assets/question9.png)

#### How many "Fiction" versus "Non-Fiction" books were published in each year
```python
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
```
![question10](/assets/question10.png)