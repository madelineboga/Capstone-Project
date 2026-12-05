
import pandas as pd
import matplotlib.pyplot as plt

# Load the retail sales dataset
df = pd.read_csv("capstone_retail.csv")

# Display the first five rows
print("FIRST FIVE ROWS:")
print(df.head())

# Display number of rows and columns
print("\nDATASET SHAPE:")
print(df.shape)

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates().copy()

# Convert Unit Price from text to numbers
df["Unit Price"] = (
    df["Unit Price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["Unit Price"] = pd.to_numeric(
    df["Unit Price"], errors="coerce"
)

# Check the results
print("\nROWS AFTER REMOVING DUPLICATES:")
print(len(df))

print("\nUNIT PRICE DATA TYPE:")
print(df["Unit Price"].dtype)

print("\nFIRST FIVE CLEANED PRICES:")
print(df["Unit Price"].head())

# Handle missing values

# Remove rows with missing dates or quantities
df = df.dropna(subset=["Order Date", "Quantity Sold", "Unit Price"]).copy()

# Replace missing regions with Unknown
df["Region"] = df["Region"].fillna("Unknown")

# Check remaining missing values
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nROWS AFTER CLEANING:")
print(len(df))

# Check for unusual quantities
print("\nQUANTITY SOLD STATISTICS:")
print(df["Quantity Sold"].describe())

# Show the 10 largest quantities
print("\nTOP 10 LARGEST QUANTITIES:")
print(df.nlargest(10, "Quantity Sold")[
    ["Product Category", "Quantity Sold", "Unit Price"]
])

# Check product category names
print("\nPRODUCT CATEGORIES:")
print(df["Product Category"].value_counts())


# Exclude zero-quantity transactions and unusually large quantities (9,999)
df = df[df["Quantity Sold"] > 0]
df = df[df["Quantity Sold"] < 9999].copy()

# Standardize product category names
df["Product Category"] = (
    df["Product Category"]
    .str.strip()
    .str.lower()
)

# Fix spelling errors
df["Product Category"] = df["Product Category"].replace({
    "electronix": "electronics",
    "furnitu re": "furniture"
})

# Capitalize category names consistently
df["Product Category"] = df["Product Category"].str.title()

# Display cleaned categories
print("\nFINAL PRODUCT CATEGORIES:")
print(df["Product Category"].value_counts())

# Display remaining rows
print("\nFINAL ROW COUNT:")
print(len(df))

# Calculate revenue
df["Revenue"] = df["Unit Price"] * df["Quantity Sold"]

print("\nTOTAL SALES REVENUE:")
print(f"${df['Revenue'].sum():,.2f}")

# Business Question 1:
# Which product category generates the most revenue?

category_sales = (
    df.groupby("Product Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nREVENUE BY PRODUCT CATEGORY:")
print(category_sales.to_string(float_format=lambda x: f"${x:,.2f}"))

print("\nHIGHEST REVENUE CATEGORY:")
print(category_sales.idxmax())

# Chart 1: Revenue by product category
plt.figure(figsize=(10, 6))

category_sales.plot(kind="bar", color="steelblue")

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Save chart for the capstone report
plt.savefig("revenue_by_category.png", dpi=300)
plt.close()

print("\nChart saved: revenue_by_category.png")

# Business Question 2:
# Which region generates the most revenue?

region_sales = (
    df.groupby("Region")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nREVENUE BY REGION:")
print(region_sales)

# Chart 2: Revenue by region
plt.figure(figsize=(9, 6))

region_sales.plot(kind="bar", color="steelblue")

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("revenue_by_region.png", dpi=300)
plt.close()

print("\nChart saved: revenue_by_region.png")

# Business Question 3:
# Which customer segment generates the most revenue?

segment_sales = (
    df.groupby("Customer Segment")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nREVENUE BY CUSTOMER SEGMENT:")
print(segment_sales)

# Chart 3: Revenue by customer segment
plt.figure(figsize=(8, 6))

segment_sales.plot(kind="bar", color="steelblue")

plt.title("Revenue by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("revenue_by_segment.png", dpi=300)
plt.close()

print("\nChart saved: revenue_by_segment.png")
