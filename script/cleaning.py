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