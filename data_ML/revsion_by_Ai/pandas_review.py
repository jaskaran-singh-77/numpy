# %%
# ============================================================
# PANDAS COMPLETE REVIEW GUIDE
# Run each cell with Shift+Enter
# ============================================================

import pandas as pd
import numpy as np

print("=" * 60)
print("PANDAS REVIEW - Everything You Practiced")
print("=" * 60)

# %%
# ============================================================
# PART 1: CREATING DATAFRAMES
# ============================================================
print("\n[PART 1] Creating DataFrames")
print("=" * 60)

# Method 1: From a dictionary (most common for manual data)
data = {
    "Player":  ["Virat", "Rohit", "Dhoni"],
    "Matches": [250, 230, 350],
    "Runs":    [12000, 9500, 10500]
}
df1 = pd.DataFrame(data)
print("From dictionary:")
print(df1)
print()

# Method 2: From list of lists
data = [[1, "Raj", 25],
        [2, "Priya", 30],
        [3, "Arjun", 22]]
df2 = pd.DataFrame(data, columns=["ID", "Name", "Age"])
print("From list of lists:")
print(df2)
print()

# Method 3: From CSV file (MOST COMMON in real life)
# df = pd.read_csv("filename.csv")
print("From CSV: df = pd.read_csv('filename.csv')")


# %%
# ============================================================
# PART 2: EXPLORING DATAFRAMES (First thing you always do!)
# ============================================================
print("\n[PART 2] Exploring DataFrames")
print("=" * 60)

# Create sample data
cricket = pd.DataFrame({
    "Player": ["Virat", "Rohit", "Dhoni", "Bumrah", "Sachin"],
    "Matches": [250, 230, 350, 120, 463],
    "Runs": [12000, 9500, 10500, 500, 18000],
    "Average": [59.3, 45.2, 50.1, 8.2, 53.4]
})

print("df.head()      → First 5 rows")
print(cricket.head())
print()

print("df.tail()      → Last 5 rows")
print(cricket.tail(3))
print()

print("df.shape       → (rows, columns)")
print(cricket.shape)
print()

print("df.size        → Total elements")
print(cricket.size)
print()

print("df.columns     → Column names")
print(cricket.columns)
print()

print("df.info()      → Data types and missing values")
print(cricket.info())
print()

print("df.describe()  → Statistics (mean, min, max, std)")
print(cricket.describe())


# %%
# ============================================================
# PART 3: SELECTING DATA
# ============================================================
print("\n[PART 3] Selecting Data")
print("=" * 60)

# Select one column
print("df['column_name'] → Get one column")
print(cricket["Player"])
print()

# Select multiple columns
print("df[['col1', 'col2']] → Get multiple columns")
print(cricket[["Player", "Runs"]])
print()

# Select rows by index
print("df.iloc[0] → First row by position")
print(cricket.iloc[0])
print()

print("df.iloc[0:3] → First 3 rows")
print(cricket.iloc[0:3])


# %%
# ============================================================
# PART 4: FILTERING DATA (Super Important!)
# ============================================================
print("\n[PART 4] Filtering Data")
print("=" * 60)

# Filter rows based on condition
print("df[df['column'] > value] → Filter rows")
print("\nPlayers with more than 10000 runs:")
print(cricket[cricket["Runs"] > 10000])
print()

print("Players with average > 50:")
print(cricket[cricket["Average"] > 50])
print()

# Multiple conditions
print("Multiple conditions with & (and) or | (or):")
print("\nPlayers with Runs > 10000 AND Average > 50:")
print(cricket[(cricket["Runs"] > 10000) & (cricket["Average"] > 50)])
print()

# Filter by exact match
print("Filter by exact value:")
print(cricket[cricket["Player"] == "Virat"])


# %%
# ============================================================
# PART 5: VALUE_COUNTS() - Count Unique Values
# ============================================================
print("\n[PART 5] value_counts() - Counting Unique Values")
print("=" * 60)

# Create sample data with duplicates
teams = pd.DataFrame({
    "Match": [1, 2, 3, 4, 5, 6, 7, 8],
    "Winner": ["MI", "CSK", "MI", "RCB", "MI", "CSK", "MI", "KKR"]
})

print("Original data:")
print(teams)
print()

print("teams['Winner'].value_counts() → Count each team's wins")
print(teams["Winner"].value_counts())
print()

print("Get top 3:")
print(teams["Winner"].value_counts().head(3))
print()

print("Get as percentages:")
print(teams["Winner"].value_counts(normalize=True))


# %%
# ============================================================
# PART 6: USEFUL DATAFRAME METHODS
# ============================================================
print("\n[PART 6] Useful DataFrame Methods")
print("=" * 60)

print("df['column'].unique() → Get unique values")
print(teams["Winner"].unique())
print()

print("df['column'].nunique() → Count unique values")
print(teams["Winner"].nunique())
print()

print("df['column'].sum() → Sum of column")
print(cricket["Runs"].sum())
print()

print("df['column'].mean() → Average")
print(cricket["Runs"].mean())
print()

print("df['column'].max() → Maximum")
print(cricket["Runs"].max())
print()

print("df['column'].min() → Minimum")
print(cricket["Runs"].min())
print()

print("df['column'].std() → Standard deviation")
print(cricket["Runs"].std())


# %%
# ============================================================
# PART 7: COMBINING FILTERING AND ANALYSIS
# ============================================================
print("\n[PART 7] Combining Filtering and Analysis")
print("=" * 60)

# Real-world example pattern
print("Pattern: Filter → Analyze")
print()

# Example 1: Average runs of players with > 200 matches
high_matches = cricket[cricket["Matches"] > 200]
print("Players with > 200 matches:")
print(high_matches)
print(f"Their average runs: {high_matches['Runs'].mean():.2f}")
print()

# Example 2: Count how many players have average > 50
high_avg_count = len(cricket[cricket["Average"] > 50])
print(f"Players with average > 50: {high_avg_count}")
print()

# Example 3: Get player with most runs
top_scorer = cricket[cricket["Runs"] == cricket["Runs"].max()]
print("Top scorer:")
print(top_scorer)


# %%
# ============================================================
# PART 8: REAL IPL DATA ANALYSIS PATTERNS
# ============================================================
print("\n[PART 8] Real IPL Data Analysis Patterns")
print("=" * 60)

# These are the patterns you used with IPL data
print("""
Common patterns you practiced:

1. Load data:
   df = pd.read_csv("matches.csv")

2. Explore:
   df.head()
   df.shape
   df.columns
   df.info()

3. Count winners:
   df["winner"].value_counts()

4. Filter by team:
   mi_wins = df[df["winner"] == "Mumbai Indians"]
   
5. Analyze filtered data:
   mi_wins["city"].value_counts()
   
6. Get top values:
   df["winner"].value_counts().head(5)
   
7. Get the most common value:
   df["winner"].value_counts().index[0]
   
8. Count filtered rows:
   len(df[df["winner"] == "Mumbai Indians"])
   
9. Multiple filters:
   bat_wins = df[df["toss_decision"] == "bat"]
   bat_wins["winner"].value_counts()
""")


# %%
# ============================================================
# PART 9: COMMON MISTAKES TO AVOID
# ============================================================
print("\n[PART 9] Common Mistakes to Avoid")
print("=" * 60)

print("""
❌ WRONG:
df[df["winner"=="Mumbai Indians"]]
   Brackets in wrong place!

✅ CORRECT:
df[df["winner"]=="Mumbai Indians"]
   Close "winner" first, then compare


❌ WRONG:
df["Winner"]  # Capital W
   Column names are case-sensitive!

✅ CORRECT:
df["winner"]  # Lowercase w


❌ WRONG:
df[df["winner"]=="Mumbai Indians"].value_counts()
   Counts ALL columns (messy!)

✅ CORRECT:
df[df["winner"]=="Mumbai Indians"]["city"].value_counts()
   Pick ONE column to count


❌ WRONG:
print(df.min)  # Missing ()

✅ CORRECT:
print(df.min())  # Methods need ()
""")


# %%
# ============================================================
# PART 10: QUICK REFERENCE CHEAT SHEET
# ============================================================
print("\n[PART 10] Quick Reference Cheat Sheet")
print("=" * 60)

print("""
CREATING:
  pd.DataFrame(dict)           Create from dictionary
  pd.read_csv("file.csv")      Load from CSV

EXPLORING:
  df.head()                    First 5 rows
  df.tail()                    Last 5 rows
  df.shape                     (rows, columns)
  df.columns                   Column names
  df.info()                    Data types
  df.describe()                Statistics

SELECTING:
  df["column"]                 One column
  df[["col1", "col2"]]         Multiple columns
  df.iloc[0]                   Row by position

FILTERING:
  df[df["col"] > value]        Filter rows
  df[df["col"] == "text"]      Exact match
  df[(condition1) & (condition2)]  Multiple conditions

ANALYZING:
  df["col"].value_counts()     Count unique values
  df["col"].unique()           Get unique values
  df["col"].sum()              Sum
  df["col"].mean()             Average
  df["col"].max()              Maximum
  df["col"].min()              Minimum
  len(df)                      Number of rows

COMBINING:
  filtered = df[df["col"] > 50]
  filtered["other_col"].value_counts()
""")

print("\n" + "=" * 60)
print("PANDAS REVIEW COMPLETE!")
print("Practice these patterns with real datasets")
print("=" * 60)
