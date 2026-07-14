# %%
# ============================================================
# COMPLETE GROUPBY GUIDE
# Everything you need to know about groupby()
# Run each cell with Shift+Enter
# ============================================================
#%%
import pandas as pd
import numpy as np

print("=" * 60)
print("PANDAS GROUPBY - COMPLETE GUIDE")
print("=" * 60)

# %%
# ============================================================
# PART 1: WHAT IS GROUPBY?
# ============================================================
print("\n[PART 1] What is groupby?")
print("=" * 60)

print("""
groupby() splits data into groups based on a column,
then applies a function to each group.

Think of it like:
1. SPLIT: Divide data into groups
2. APPLY: Do something to each group (count, sum, mean, etc.)
3. COMBINE: Put results back together

Example: Group students by class, then calculate average marks
""")

# Sample data
students = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Class": ["A", "B", "A", "B", "A"],
    "Marks": [85, 90, 78, 88, 92]
})

print("Original data:")
print(students)
print()

print("Group by Class and get average marks:")
result = students.groupby("Class")["Marks"].mean()
print(result)
print()

print("What happened:")
print("1. Split by Class: A group [Alice, Charlie, Eve]")
print("                   B group [Bob, David]")
print("2. Calculate mean: A → (85+78+92)/3 = 85")
print("                   B → (90+88)/2 = 89")
print("3. Combine results into a Series")


# %%
# ============================================================
# PART 2: BASIC SYNTAX
# ============================================================
print("\n[PART 2] Basic Syntax")
print("=" * 60)

print("""
SYNTAX:
df.groupby("column_to_group_by")["column_to_aggregate"].function()
    ↓              ↓                      ↓                    ↓
DataFrame    Group by this          Work on this         What to do
""")

# Create sample data
sales = pd.DataFrame({
    "Product": ["Apple", "Banana", "Apple", "Banana", "Apple"],
    "Store": ["A", "A", "B", "B", "A"],
    "Sales": [100, 150, 120, 180, 90]
})

print("Sample data:")
print(sales)
print()

# Example 1: Count
print("1. Count sales per product:")
print(sales.groupby("Product")["Sales"].count())
print()

# Example 2: Sum
print("2. Total sales per product:")
print(sales.groupby("Product")["Sales"].sum())
print()

# Example 3: Mean
print("3. Average sales per product:")
print(sales.groupby("Product")["Sales"].mean())


# %%
# ============================================================
# PART 3: RETURN TYPES
# ============================================================
print("\n[PART 3] Return Types")
print("=" * 60)

data = pd.DataFrame({
    "Team": ["MI", "CSK", "MI", "CSK", "MI"],
    "Runs": [180, 170, 190, 165, 175],
    "hatrict":[2,3,1,5,9]
})

# Returns DataFrameGroupBy object (not useful directly)
grouped = data.groupby("Team")
print("1. groupby() alone:")
print(type(grouped))
print(grouped)
print()

# Returns Series (one column aggregated)
result1 = data.groupby("Team")["Runs"].sum()
print("2. groupby()['column'].function() → Series:")
print(type(result1))
print(result1)
print()

# Returns DataFrame (multiple columns or agg())
result2 = data.groupby("Team").sum()
print("3. groupby().function() → DataFrame:")
print(type(result2))
print(result2)


# %%
# ============================================================
# PART 4: COMMON AGGREGATION FUNCTIONS
# ============================================================
print("\n[PART 4] Common Aggregation Functions")
print("=" * 60)

scores = pd.DataFrame({
    "Player": ["Virat", "Rohit", "Virat", "Rohit", "Virat"],
    "Runs": [50, 60, 80, 45, 70]
})

print("Sample data:")
print(scores)
print()

print("count()  → Count non-null values")
print(scores.groupby("Player")["Runs"].count())
print()

print("sum()    → Total")
print(scores.groupby("Player")["Runs"].sum())
print()

print("mean()   → Average")
print(scores.groupby("Player")["Runs"].mean())
print()

print("max()    → Maximum")
print(scores.groupby("Player")["Runs"].max())
print()

print("min()    → Minimum")
print(scores.groupby("Player")["Runs"].min())
print()

print("std()    → Standard deviation")
print(scores.groupby("Player")["Runs"].std())
print()

print("median() → Median")
print(scores.groupby("Player")["Runs"].median())


# %%
# ============================================================
# PART 5: MULTIPLE AGGREGATIONS WITH agg()
# ============================================================
print("\n[PART 5] Multiple Aggregations with agg()")
print("=" * 60)

matches = pd.DataFrame({
    "Team": ["MI", "CSK", "MI", "CSK", "MI", "CSK"],
    "Runs": [180, 170, 190, 165, 175, 185],
    "Wickets": [7, 8, 6, 9, 7, 5]
})

print("Sample data:")
print(matches)
print()

# Single aggregation
print("1. Single function:")
print(matches.groupby("Team")["Runs"].mean())
print()

# Multiple functions on one column
print("2. Multiple functions on one column:")
print(matches.groupby("Team")["Runs"].agg(["mean", "sum", "max"]))
print()

# Different functions on different columns
print("3. Different functions on different columns:")
result = matches.groupby("Team").agg({
    "Runs": ["mean", "sum"],
    "Wickets": ["mean", "max"]
})
print(result)


# %%
# ============================================================
# PART 6: GROUPING BY MULTIPLE COLUMNS
# ============================================================
print("\n[PART 6] Grouping by Multiple Columns")
print("=" * 60)

sales_data = pd.DataFrame({
    "Year": [2020, 2020, 2021, 2021, 2020, 2021],
    "Product": ["A", "B", "A", "B", "A", "B"],
    "Sales": [100, 150, 120, 180, 90, 200]
})

print("Sample data:")
print(sales_data)
print()

print("Group by Year AND Product:")
result = sales_data.groupby(["Year", "Product"])["Sales"].sum()
print(result)
print()

print("This creates a MultiIndex Series:")
print(f"Type: {type(result)}")
print(f"Index levels: {result.index.names}")


# %%
# ============================================================
# PART 7: REAL IPL EXAMPLES
# ============================================================
print("\n[PART 7] Real IPL Examples")
print("=" * 60)

# Simulate IPL data
np.random.seed(42)
ipl = pd.DataFrame({
    "Season": np.random.choice([2017, 2018, 2019], size=20),
    "Winner": np.random.choice(["MI", "CSK", "KKR"], size=20),
    "Runs": np.random.randint(150, 200, size=20),
    "Wickets": np.random.randint(5, 10, size=20)
})

print("Sample IPL data:")
print(ipl.head())
print()

# Example 1: Wins per team
print("1. Total wins per team:")
print(ipl.groupby("Season")["Winner"].count())
print()

print(ipl.groupby(["Season","Winner"])[["Runs","Wickets"]].sum())
print(ipl.groupby(["Season","Winner"]).agg({
    "Runs":["sum","mean",],
    "Season":"count",
    "Wickets":["mean"]
}))
print(ipl.groupby("Winner")["Runs"].mean())





















# Example 2: Average runs per team
print("2. Average runs scored by each winner:")
print(ipl.groupby("Winner")["Runs"].mean())
print()

# Example 3: Multiple stats
print("3. Complete stats per team:")
stats = ipl.groupby("Winner").agg({
    "Winner": "count",      # Total wins
    "Runs": ["mean", "max","count"],  # Avg and max runs
    "Wickets": "mean"       # Avg wickets
})
print(stats)


# %%
# ============================================================
# PART 8: GROUPBY vs VALUE_COUNTS
# ============================================================
print("\n[PART 8] groupby() vs value_counts()")
print("=" * 60)

teams = pd.DataFrame({
    "Winner": ["MI", "CSK", "MI", "KKR", "MI", "CSK"]
})

print("Sample data:")
print(teams)
print()

print("Method 1: value_counts() - Simple counting")
result1 = teams["Winner"].value_counts()
print(result1)
print(f"Sorted by: Count (highest first)")
print()

print("Method 2: groupby().count() - More flexible")
result2 = teams.groupby("Winner")["Winner"].count()
print(result2)
print(f"Sorted by: Name (alphabetical)")
print()

print("When to use:")
print("  value_counts() → Quick counting, sorted by count")
print("  groupby()      → Multiple operations, more control")


# %%
# ============================================================
# PART 9: ACCESSING GROUPS
# ============================================================
print("\n[PART 9] Accessing Individual Groups")
print("=" * 60)

data = pd.DataFrame({
    "Team": ["MI", "CSK", "MI", "CSK", "MI"],
    "Runs": [180, 170, 190, 165, 175]
})

print("Sample data:")
print(data)
print()

# Create grouped object
grouped = data.groupby("Team")

print("1. Get one group:")
mi_data = grouped.get_group("MI")
print("MI group:")
print(mi_data)
print()

print("2. Iterate through groups:")
for name, group in grouped:
    print(f"\nTeam: {name}")
    print(group)


# %%
# ============================================================
# PART 10: RESETTING INDEX
# ============================================================
print("\n[PART 10] Resetting Index")
print("=" * 60)

data = pd.DataFrame({
    "Team": ["MI", "CSK", "MI", "CSK"],
    "Runs": [180, 170, 190, 165]
})

print("Sample data:")
print(data)
print()

# Without reset_index (Series with Team as index)
result1 = data.groupby("Team")["Runs"].sum()
print("Without reset_index() - Series:")
print(result1)
print(type(result1))
print()

# With reset_index (DataFrame with Team as column)
result2 = data.groupby("Team")["Runs"].sum().reset_index()
print("With reset_index() - DataFrame:")
print(result2)
print(type(result2))


# %%
# ============================================================
# PART 11: FILTERING GROUPS
# ============================================================
print("\n[PART 11] Filtering Groups")
print("=" * 60)

sales = pd.DataFrame({
    "Product": ["A", "B", "A", "B", "A", "C"],
    "Sales": [100, 50, 120, 60, 90, 30]
})

print("Sample data:")
print(sales)
print()

print("Keep only products with total sales > 150:")
result = sales.groupby("Product").filter(lambda x: x["Sales"].sum() > 150)
print(result)
print()

print("Explanation:")
print("  Product A: 100+120+90 = 310 > 150 ✓ Keep")
print("  Product B: 50+60 = 110 < 150 ✗ Remove")
print("  Product C: 30 < 150 ✗ Remove")


# %%
# ============================================================
# PART 12: QUICK REFERENCE CHEAT SHEET
# ============================================================
print("\n[PART 12] Quick Reference Cheat Sheet")
print("=" * 60)

print("""
BASIC SYNTAX:
  df.groupby("column")["column2"].function()

COMMON FUNCTIONS:
  .count()      Count non-null values
  .sum()        Sum
  .mean()       Average
  .max()        Maximum
  .min()        Minimum
  .std()        Standard deviation
  .median()     Median

MULTIPLE AGGREGATIONS:
  df.groupby("col").agg(["mean", "sum", "max"])
  df.groupby("col").agg({"col1": "mean", "col2": "sum"})

MULTIPLE COLUMNS:
  df.groupby(["col1", "col2"])["col3"].sum()

RETURN TYPES:
  df.groupby("col")                    → GroupBy object
  df.groupby("col")["col2"].sum()      → Series
  df.groupby("col").sum()              → DataFrame
  df.groupby("col").agg({...})         → DataFrame

RESET INDEX:
  df.groupby("col")["col2"].sum().reset_index()

REAL EXAMPLES:
  # Count wins per team
  df.groupby("winner")["id"].count()
  
  # Average runs per team
  df.groupby("team")["runs"].mean()
  
  # Multiple stats
  df.groupby("team").agg({
      "runs": ["mean", "max"],
      "wickets": "sum"
  })
""")

print("\n" + "=" * 60)
print("GROUPBY GUIDE COMPLETE!")
print("Practice with your IPL dataset")
print("=" * 60)
