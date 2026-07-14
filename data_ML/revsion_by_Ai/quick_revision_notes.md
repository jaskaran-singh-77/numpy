# 📝 Quick Revision Notes - Data Science Basics

## 🔵 NumPy Cheat Sheet

### Array Creation
```python
import numpy as np

a = np.array([1, 2, 3])          # From list
b = np.zeros((3, 3))              # 3x3 of zeros
c = np.ones((2, 4))               # 2x4 of ones
d = np.random.rand(2, 3)          # Random 2x3
```

### Array Properties
```python
a.shape      # (3,) - dimensions
a.ndim       # 1 - number of dimensions
a.size       # 3 - total elements
a.dtype      # int64 - data type
```

### Math Operations
```python
np.sin(a)       # Sine of each element
np.sqrt(a)      # Square root
np.log(a)       # Natural logarithm
a * 2           # Multiply by 2
a + b           # Add arrays
```

### Statistics
```python
a.sum()         # Sum all elements
a.mean()        # Average
a.max()         # Maximum value
a.min()         # Minimum value
a.std()         # Standard deviation
```

### Boolean Indexing
```python
a[a > 5]                    # Elements > 5
a[(a > 5) & (a < 10)]       # Between 5 and 10
```

---

## 🟢 Pandas Cheat Sheet

### DataFrame Creation
```python
import pandas as pd

# From dictionary
df = pd.DataFrame({
    "name": ["A", "B", "C"],
    "age": [25, 30, 35]
})

# From CSV
df = pd.read_csv("file.csv")
```

### Exploration
```python
df.head()           # First 5 rows
df.tail()           # Last 5 rows
df.shape            # (rows, columns)
df.columns          # Column names
df.info()           # Data types, nulls
df.describe()       # Statistics
df["col"].unique()  # Unique values
```

### Filtering (Single Condition)
```python
df[df["age"] > 25]              # Age > 25
df[df["name"] == "John"]        # Name is John
df[df["salary"].notnull()]      # Not null
```

### Filtering (Multiple Conditions)
```python
# AND (&)
df[(df["age"] > 25) & (df["salary"] > 50000)]

# OR (|)
df[(df["city"] == "NYC") | (df["city"] == "LA")]

# NOT (~)
df[~(df["status"] == "inactive")]
```

### Value Counts
```python
df["column"].value_counts()         # Count unique values
df["column"].value_counts().head()  # Top 5
```

### GroupBy
```python
# Single aggregation
df.groupby("category")["value"].mean()

# Multiple aggregations
df.groupby("category").agg({
    "value": ["mean", "sum", "count"],
    "price": "max"
})

# Sort results
df.groupby("cat")["val"].mean().sort_values(ascending=False)
```

### Missing Data
```python
df["col"].isnull()                    # Check nulls
df["col"].isnull().sum()              # Count nulls
df["col"].fillna(0, inplace=True)     # Fill with 0
df["col"].fillna(df["col"].median())  # Fill with median
df.dropna(subset=["col"])             # Drop null rows
```

### Sorting
```python
df.sort_values(by="column")                    # Ascending
df.sort_values(by="column", ascending=False)   # Descending
df.sort_values(by=["col1", "col2"])            # Multiple columns
```

### Creating Columns
```python
df["new_col"] = df["col1"] + df["col2"]       # Add columns
df["ratio"] = df["numerator"] / df["denom"]   # Division
```

### Dropping Rows/Columns
```python
df.drop([0, 1, 2])                  # Drop rows by index
df.drop(["col1", "col2"], axis=1)   # Drop columns
df[df["age"] > 18]                  # Keep age > 18 (filter)
```

---

## 🟡 Matplotlib Cheat Sheet

### Bar Chart
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 6))
plt.bar(categories, values, color="blue")
plt.title("My Chart")
plt.xlabel("X Label")
plt.ylabel("Y Label")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

### Horizontal Bar Chart
```python
plt.barh(categories, values)
```

### Scatter Plot
```python
plt.scatter(x, y, alpha=0.6, color="red", s=50)
plt.xlabel("X")
plt.ylabel("Y")
plt.show()
```

### Line Chart
```python
plt.plot(x, y, color="green", linewidth=2, marker="o")
```

### Histogram
```python
plt.hist(data, bins=20, color="purple", alpha=0.7)
```

### Subplots
```python
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)  # 2 rows, 2 cols, position 1
plt.bar(x, y)

plt.subplot(2, 2, 2)  # Position 2
plt.scatter(x, y)

plt.tight_layout()
plt.show()
```

### Plotting Pandas Data
```python
counts = df["column"].value_counts()

plt.bar(counts.index, counts.values)  # Use .index and .values
plt.show()
```

---

## 🟣 Seaborn Cheat Sheet

### Heatmap
```python
import seaborn as sns

# Correlation heatmap
corr = df.corr(numeric_only=True)

plt.figure(figsize=(10, 8))
sns.heatmap(corr, 
            annot=True,        # Show values
            fmt='.2f',         # 2 decimals
            cmap='coolwarm',   # Color scheme
            center=0,          # Center at 0
            square=True)       # Square cells
plt.show()
```

---

## 🔴 Common Mistakes & Fixes

### Mistake 1: Series vs DataFrame
```python
# ❌ WRONG
series = df["column"]
series.sort_values(by="column")  # ERROR! Series doesn't have 'by'

# ✅ RIGHT
series = df["column"]
series.sort_values()  # No 'by' needed for Series

# OR use DataFrame
df_subset = df[["column"]]
df_subset.sort_values(by="column")
```

### Mistake 2: Triple Brackets
```python
# ❌ WRONG
df[df[df["col"] == "value"].other_col > 5]

# ✅ RIGHT
df[(df["col"] == "value") & (df["other_col"] > 5)]
```

### Mistake 3: Lost Results
```python
# ❌ WRONG
df.groupby("cat")["val"].mean()  # Result disappears!

# ✅ RIGHT
result = df.groupby("cat")["val"].mean()
print(result)
```

### Mistake 4: Forgetting Assignment
```python
# ❌ WRONG
df["col"].fillna(0)  # Doesn't change df!

# ✅ RIGHT
df["col"] = df["col"].fillna(0)
# OR
df["col"].fillna(0, inplace=True)
```

### Mistake 5: Wrong Filter Syntax
```python
# ❌ WRONG
df[df["col"=="value"]]

# ✅ RIGHT
df[df["col"] == "value"]
```

---

## 🎯 Series vs DataFrame

| Feature | Series (1D) | DataFrame (2D) |
|---------|------------|----------------|
| **Create** | `df["col"]` | `df[["col"]]` or `df` |
| **Sort** | `.sort_values()` | `.sort_values(by="col")` |
| **Corr** | `.corr(other)` | `.corr(numeric_only=True)` |
| **Type** | `pandas.Series` | `pandas.DataFrame` |
| **Shape** | `(n,)` | `(n, m)` |

```python
# Check what you have
print(type(variable))

# If Series:
series.sort_values()
series.value_counts()
series.mean()

# If DataFrame:
df.sort_values(by="column")
df.corr(numeric_only=True)
df.groupby("col")
```

---

## 💡 Boolean Operators

```python
# Single condition
df[df["age"] > 25]

# AND (&) - both must be true
df[(df["age"] > 25) & (df["salary"] > 50000)]

# OR (|) - at least one must be true
df[(df["city"] == "NYC") | (df["city"] == "LA")]

# NOT (~) - opposite
df[~(df["status"] == "inactive")]

# Multiple conditions
df[(df["age"] > 25) & (df["age"] < 60) & (df["salary"] > 40000)]
```

**Remember**: Always use parentheses `()` around each condition!

---

## 📊 Correlation Guide

### Calculate Correlation
```python
# Full correlation matrix
corr_matrix = df.corr(numeric_only=True)

# Correlation with one column
corr_matrix["column_name"]

# Correlation between two specific columns
df["col1"].corr(df["col2"])
```

### Interpret Correlation
- **+1.0**: Perfect positive (both increase together)
- **+0.7 to +1.0**: Strong positive
- **+0.3 to +0.7**: Moderate positive
- **-0.3 to +0.3**: Weak/no correlation
- **-0.7 to -0.3**: Moderate negative
- **-1.0 to -0.7**: Strong negative
- **-1.0**: Perfect negative (one up, other down)

---

## 🚀 Quick Commands Reference

### Load Data
```python
df = pd.read_csv("file.csv")
```

### Explore
```python
df.head()
df.shape
df.columns
df.info()
```

### Filter
```python
df[df["col"] == value]
df[(condition1) & (condition2)]
```

### Aggregate
```python
df["col"].value_counts()
df.groupby("cat")["val"].mean()
```

### Visualize
```python
plt.bar(x, y)
plt.scatter(x, y)
sns.heatmap(data)
```

### Clean
```python
df["col"].fillna(value)
df.dropna()
df.drop_duplicates()
```

---

## 🎓 Practice Exercises

### Exercise 1: Filter and Count
```python
# Find all players from Spain with rating > 80
spanish_stars = df[(df["nationality"] == "Spain") & (df["rating"] > 80)]
print(len(spanish_stars))
```

### Exercise 2: GroupBy and Visualize
```python
# Average salary by department
avg_sal = df.groupby("department")["salary"].mean()

plt.bar(avg_sal.index, avg_sal.values)
plt.title("Average Salary by Department")
plt.show()
```

### Exercise 3: Value for Money
```python
# Find best value players
df["value_score"] = df["rating"] / (df["price"] / 1_000_000)
best_value = df.sort_values("value_score", ascending=False).head(10)
print(best_value[["name", "rating", "price", "value_score"]])
```

### Exercise 4: Correlation Analysis
```python
# Find which stats correlate with performance
corr = df.corr(numeric_only=True)
performance_corr = corr["performance"].sort_values(ascending=False)
print(performance_corr)

# Visualize
plt.barh(performance_corr.index, performance_corr.values)
plt.title("Correlation with Performance")
plt.show()
```

---

## 🔥 Pro Tips

1. **Always check type**: `print(type(variable))`
2. **Use meaningful names**: `corr_matrix` not `k`
3. **Assign results**: `result = df.groupby()...`
4. **Parentheses for conditions**: `(cond1) & (cond2)`
5. **Check shape**: `df.shape` before operations
6. **Save plots**: `plt.savefig("chart.png")`
7. **Comment your code**: Explain WHY, not WHAT
8. **Test on small data first**: `df.head(10)` before full dataset

---

## 📚 When to Use What

**Want to compare categories?** → Bar chart  
**Want to see trend over time?** → Line chart  
**Want to see relationship?** → Scatter plot  
**Want to see distribution?** → Histogram  
**Want to see correlations?** → Heatmap  
**Want to find outliers?** → Box plot

**Want to filter data?** → `df[df["col"] == value]`  
**Want to count values?** → `.value_counts()`  
**Want to group and aggregate?** → `.groupby()`  
**Want to find missing data?** → `.isnull()`  
**Want statistics?** → `.describe()`

---

**Remember**: Practice daily, read error messages, and don't give up! 🚀
