# Learning Analysis: num.py

## File Overview
This file contains your practice exercises for **NumPy, Pandas, and Matplotlib**. It shows your journey from basic array operations to a full data analysis project on FIFA player data. You worked on:
- NumPy arrays and mathematical operations
- Pandas DataFrames and data filtering
- IPL cricket dataset analysis
- FIFA football players dataset analysis (main project)
- Data visualization with Matplotlib and Seaborn
- Data cleaning (handling missing values)
- Finding correlations and "value for money" players

---

## Code Block Analysis (What Each Section Does)

### **Section 1: Commented Out NumPy Basics (Lines 1-66)**
**What it does:** This is your early practice with NumPy. It's commented out (you finished practicing it).

**What you learned here:**
- Creating arrays: `np.array([1,2,3])`
- Array dimensions: `a.ndim` (tells you if it's 1D, 2D, etc.)
- Array shape: `c.shape` (tells you the size like (2,3))
- Data type: `a.dtype` (int32, float64, etc.)
- Memory size: `a.nbytes` (how much memory it uses)
- Array indexing: `a[0,:,1]` (selecting specific elements)
- Creating special arrays: `np.zeros()`, `np.ones()`, `np.full()`, `np.full_like()`
- Random arrays: `np.random.rand()`, `np.random.randint()`
- Array slicing: `k[0,3]`, `k[:,3]`, `k[1:2]`

---

### **Section 2: Active NumPy Practice (Lines 68-99)**
**What it does:** You created a 1D array with 12 numbers and performed various operations.

```python
a = np.array([1,2,3,4,5,67,8,9,30,60,45,6])
print(np.sin(a))      # Calculate sine of each number
print(np.sqrt(a))     # Square root of each number
a.reshape(2,6)        # Change shape to 2 rows, 6 columns
print(a*2)            # Multiply every number by 2
```

**Concepts used:**
- **Mathematical functions**: `np.sin()`, `np.sqrt()` - apply math to entire arrays at once
- **Reshaping**: `reshape(2,6)` - reorganize data into different dimensions
- **Aggregations**: `sum()`, `max()`, `min()`, `std()`, `mean()` - summarize data
- **Array arithmetic**: `a*2`, `c+b` - element-wise operations
- **Concatenation**: `np.concatenate([c,b])` - combine arrays
- **Boolean indexing**: `salaries[salaries>50000]` - filter arrays with conditions

**What you learned:**
- NumPy makes math operations super fast on lots of numbers
- You can filter data based on conditions (like finding all salaries > 50000)
- Arrays can be reshaped without changing the data

---

### **Section 3: Pandas Basics (Lines 101-115)**
**What it does:** Introduction to Pandas DataFrames.

```python
data = {
    "Player": ["Virat", "Rohit", ...],
    "Matches": [250, 230, ...]
}
df = pd.DataFrame(data)
```

**Concepts used:**
- Creating DataFrames from dictionaries
- Creating DataFrames from lists with column names

**What you learned:**
- DataFrames are like Excel tables in Python
- You can create them from dictionaries or lists

---

### **Section 4: IPL Dataset Analysis (Lines 117-178)**
**What it does:** Downloaded IPL cricket match data and analyzed it.

```python
a = pd.read_csv("path/to/matches.csv")
print(a.head())                          # First 5 rows
print(a.shape)                           # (rows, columns)
print(a["winner"].value_counts())        # Count wins per team
```

**Concepts used:**
- **Reading CSV**: `pd.read_csv()` - load data from files
- **Exploring data**: 
  - `head()` - see first rows
  - `shape` - dimensions
  - `columns` - column names
  - `info()` - data types and missing values
  - `describe()` - statistics summary
- **Filtering**: `a[a["winner"]=="Mumbai Indians"]` - get rows matching condition
- **Counting**: `value_counts()` - frequency of each value
- **Unique values**: `unique()` - all different values in a column
- **Chaining operations**: `a[condition]["column"].value_counts()`

**What you learned:**
- How to load real-world data from CSV files
- How to explore data to understand what's inside
- How to filter data to answer specific questions (e.g., "How many times did Mumbai Indians win?")
- How to find the most common values

**⚠️ MISTAKE FOUND (Line 137):**
```python
print(a=="Mumbai Indians".winner="True")  # ❌ WRONG SYNTAX
```
**Problem:** You're mixing comparison `==` with assignment `=`. This doesn't work.

**Fix:**
```python
print(a[a["winner"] == "Mumbai Indians"])  # ✅ CORRECT
```

---

### **Section 5: Matplotlib - IPL Visualizations (Lines 180-232)**
**What it does:** Created bar charts showing IPL team wins and match venues.

```python
top_teams = a["winner"].value_counts().head(8)
plt.bar(top_teams.index, top_teams.values, color="blue")
plt.title("IPL Teams by Total Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()
```

**Concepts used:**
- `plt.figure(figsize=(10,5))` - set chart size
- `plt.bar()` - create bar charts
- `plt.title()`, `plt.xlabel()`, `plt.ylabel()` - add labels
- `plt.xticks(rotation=45)` - rotate x-axis labels
- `plt.tight_layout()` - prevent label cutoff
- `plt.subplot(2,2,1)` - create multiple charts in one figure
- Custom colors: `color=["pink","red","green"]`

**What you learned:**
- Basic visualization with Matplotlib
- How to make charts readable (titles, labels, rotated text)
- How to create multiple charts in one figure using subplots

**⚠️ ISSUE FOUND (Line 192):**
```python
plt.bar(a["winner"].value_counts().head(5), [1,2,3,4,5], color="pink")
```
**Problem:** You're using `[1,2,3,4,5]` as the height values instead of the actual win counts. This creates a meaningless chart.

**Fix:**
```python
top_5 = a["winner"].value_counts().head(5)
plt.bar(top_5.index, top_5.values, color="pink")  # Use real data
```

---

### **Section 6: GroupBy Operations (Lines 234-243)**
**What it does:** Practiced grouping data by teams and seasons.

```python
a.groupby("winner")["id"].count()              # Total wins per team
a.groupby("winner")["win_by_runs"].mean()     # Average win margin
a.groupby("season")["winner"].value_counts()  # Wins per team per season
```

**Concepts used:**
- **GroupBy**: Split data into groups and calculate statistics for each group
- Aggregation functions: `count()`, `mean()`
- Multi-level grouping with `value_counts()`

**What you learned:**
- GroupBy is like Excel's Pivot Tables
- You can calculate statistics for each category (e.g., average runs per team)

---

### **Section 7: FIFA Dataset - Main Project (Lines 245-370)**
**What it does:** Your biggest project! Analyzing football player data to find the best value-for-money players.

#### **Part A: Data Loading & Exploration**
```python
a = pd.read_csv("fifa_players.csv")
print(a.info())
print(a.nationality.unique())
a[(a["nationality"]=="Argentina") & (a["overall_rating"] > 81)]
```

**Concepts used:**
- Loading data
- Filtering with multiple conditions using `&` (AND operator)
- Finding unique values

#### **Part B: Advanced GroupBy & Aggregations**
```python
a.groupby("nationality").agg({
    "overall_rating": ["mean", "count", "max"]
}).sort_values(("overall_rating", "mean"), ascending=False)
```

**Concepts used:**
- **`.agg()`**: Apply multiple aggregation functions at once
- Multi-column aggregation
- Sorting results
- Creating custom scoring formula: `score = mean_rating * sqrt(count)`

**What you learned:**
- How to calculate multiple statistics at once
- How to create custom scoring systems (combining multiple metrics)

**⚠️ POTENTIAL ISSUE (Line 268):**
```python
result = ovr_mean * (coun**1/2)  # ⚠️ Order of operations problem
```
**Problem:** Due to operator precedence, this calculates `coun**1` first (which equals `coun`), then divides by 2.

**What you probably meant:**
```python
result = ovr_mean * (coun**0.5)  # Square root
# OR
result = ovr_mean * np.sqrt(coun)
```

You fixed this on line 272! Good catch.

#### **Part C: Scatter Plot Visualization**
```python
plt.scatter(result["count"], result["countruy"], alpha=0.6)
```

**Concepts used:**
- `plt.scatter()` - scatter plots for relationships
- `alpha=0.6` - transparency
- `plt.annotate()` - add text labels to points

**What you learned:**
- Scatter plots show relationships between two variables
- You can highlight specific data points with annotations

---

### **Section 8: Data Cleaning (Lines 372-398)**
**What it does:** Handled missing values in the price column.

```python
print(a[a["value_euro"].isnull()])            # Find missing values
a["value_euro"].fillna(a["value_euro"].median(), inplace=True)  # Fill with median
```

**Concepts used:**
- **`.isnull()`**: Find missing (NaN) values
- **`.fillna()`**: Replace missing values
- **`inplace=True`**: Modify the original DataFrame
- Using **median** instead of mean (better for data with outliers)
- **`np.log()`**: Logarithm transformation for better scaling

**What you learned:**
- Real-world data has missing values
- Median is often better than mean for filling missing prices
- Log transformation helps when numbers vary widely (€1,000 vs €100,000,000)

---

### **Section 9: Correlation Analysis (Lines 413-464)**
**What it does:** Found which player attributes most correlate with overall rating.

```python
k = a.corr(numeric_only=True)
print(k["overall_rating"].sort_values(ascending=False))
```

**Concepts used:**
- **`.corr()`**: Calculate correlations between all numeric columns
- **Seaborn heatmap**: `sns.heatmap()` - visualize correlation matrix
- **Horizontal bar chart**: `plt.barh()` - better for long labels
- **Transposing**: `.T` - flip rows and columns

**What you learned:**
- Correlation shows which attributes matter most for player quality
- Heatmaps visualize many correlations at once
- Values close to 1 = strong positive relationship
- Values close to 0 = no relationship

---

### **Section 10: Finding Best Value Goalkeepers (Lines 466-523)**
**What it does:** Your final analysis! Finding the best goalkeepers for the price.

```python
only_gk = a[a["positions"] == "GK"]
only_gk = only_gk.drop(only_gk[only_gk["value_euro"].isnull()].index)
only_gk["price_per_rating"] = only_gk["value_euro"] / only_gk["overall_rating"]
best_value = only_gk.sort_values("price_per_rating")
```

**Concepts used:**
- Filtering by position
- **`.drop()`**: Remove rows with missing values
- Creating new calculated columns
- Sorting by custom metrics
- Setting minimum quality thresholds (rating >= 80)

**What you learned:**
- You can create custom metrics (price per rating point)
- Lower price_per_rating = better value
- Setting quality thresholds prevents choosing cheap but bad players
- You iterated on your approach (tried rating >= 80, then tried >= 70)

---

## Concepts You Used Successfully ✅

### **NumPy:**
1. Array creation and manipulation
2. Mathematical operations (sin, sqrt, multiplication)
3. Statistical functions (mean, std, min, max, sum)
4. Boolean indexing (filtering)
5. Reshaping and concatenation
6. Logarithmic transformation

### **Pandas:**
1. Reading CSV files
2. Data exploration (head, shape, info, describe, columns)
3. Filtering with boolean conditions
4. Single condition: `a[a["winner"]=="Mumbai Indians"]`
5. Multiple conditions: `a[(a["nationality"]=="Argentina") & (a["rating"] > 81)]`
6. Value counts and unique values
7. GroupBy operations with single and multiple aggregations
8. Sorting values
9. Handling missing data (isnull, fillna)
10. Creating new columns
11. Dropping rows
12. Correlation analysis

### **Matplotlib:**
1. Bar charts (vertical and horizontal)
2. Scatter plots
3. Figure sizing
4. Titles, labels, and legends
5. Color customization
6. Rotating labels
7. Subplots (multiple charts in one figure)
8. Annotations
9. Transparency (alpha)

### **Seaborn:**
1. Heatmaps for correlation visualization
2. Color maps (coolwarm)

### **Data Analysis Concepts:**
1. Exploratory Data Analysis (EDA)
2. Data cleaning
3. Aggregations and statistics
4. Filtering and querying
5. Creating custom metrics
6. Correlation analysis
7. Value-for-money analysis

---

## Mistakes & Areas for Improvement ⚠️

### **1. Syntax Errors**
**Line 137:**
```python
print(a=="Mumbai Indians".winner="True")  # ❌ WRONG
```
**Issue:** Mixed comparison and assignment operators.
**Fix:** `a[a["winner"] == "Mumbai Indians"]`

### **2. Wrong Data in Visualization**
**Line 192:**
```python
plt.bar(a["winner"].value_counts().head(5), [1,2,3,4,5], color="pink")
```
**Issue:** Used meaningless values [1,2,3,4,5] instead of actual counts.

### **3. Order of Operations Error**
**Line 268:**
```python
result = ovr_mean * (coun**1/2)  # Calculates coun**1, then divides by 2
```
**Fix:** Use `coun**0.5` or `np.sqrt(coun)`

### **4. Inconsistent Naming**
**Line 276:** `"countruy"` should be `"country"` (typo in column name)

### **5. Repeated Code**
You printed `a.columns` multiple times (lines 243, 244, 246, 257, 258, 348, 411). This clutters output.

### **6. Incomplete Scatter Plot**
**Line 459:**
```python
plt.scatter(a["overall_rating"], a["value_euro"])
plt.xlabel(ovr)  # ❌ 'ovr' is not defined
plt.ylabel()     # ❌ Missing label
```

### **7. Not Using Built-in Methods Efficiently**
**Line 504:** You used:
```python
only_gk = only_gk.drop(only_gk[only_gk["value_euro"].isnull()].index)
```
**Better way:**
```python
only_gk = only_gk.dropna(subset=["value_euro"])  # Simpler!
```

### **8. Commented Out Important Code**
**Lines 404-412:** Your Plotly interactive scatter plot is commented out. This would've been a great visualization!

---

## What You're Weak At (Topics to Study)

### **Critical Issues (Fix These First):**

1. **Syntax Precision** ⭐⭐⭐
   - Understanding operator precedence (`**`, `/`, `*`)
   - Proper use of `==` vs `=`
   - Complete function calls (don't leave empty parentheses)

2. **DataFrame Filtering Syntax** ⭐⭐⭐
   - Correct format: `df[df["column"] == value]`
   - Multiple conditions: Use `&` and `|` with parentheses
   - Example: `df[(df["A"] > 5) & (df["B"] == "X")]`

3. **Data Validation** ⭐⭐
   - Check what you're plotting (don't use dummy data like [1,2,3,4,5])
   - Verify variable names before using them
   - Check for missing values before calculations

### **Intermediate Issues (Improve Efficiency):**

4. **Built-in Methods** ⭐⭐
   - Learn shortcuts like `.dropna()` instead of manual dropping
   - Use `.query()` for complex filtering: `df.query("rating > 80 & price < 100000")`

5. **Code Organization** ⭐⭐
   - Remove repetitive prints
   - Group related operations together
   - Use meaningful variable names (not just `a`, `k`, `l`, `m`)

6. **Error Handling** ⭐
   - Check for missing values before doing math
   - Handle division by zero
   - Validate data types

### **Advanced Improvements:**

7. **Advanced Pandas Operations** ⭐
   - Multi-index operations
   - Pivot tables
   - Merge and join operations
   - Apply and transform

8. **Better Visualizations** ⭐
   - Learn more chart types (line plots, box plots, violin plots)
   - Consistent styling
   - Interactive plots (Plotly, Bokeh)

9. **Statistical Understanding** ⭐
   - When to use mean vs median
   - Understanding correlation vs causation
   - Outlier detection and handling

---

## Topics to Learn Next (Priority Order)

### **🔥 HIGH PRIORITY (Learn These NOW)**

1. **Proper DataFrame Filtering Syntax**
   - Practice: `df[df["col"] condition]`
   - Multiple conditions with `&` and `|`
   - `.isin()` for multiple values: `df[df["team"].isin(["MI", "CSK"])]`

2. **Complete Matplotlib Basics**
   - Always include ALL labels (xlabel, ylabel, title)
   - Learn when to use which plot type
   - Master subplot layouts

3. **Pandas Built-in Methods**
   - `.dropna()` - remove missing values
   - `.query()` - cleaner filtering
   - `.loc[]` and `.iloc[]` - proper indexing
   - `.apply()` - custom functions on rows/columns

4. **Debugging Skills**
   - Read error messages carefully
   - Check variable names with `print(type(variable))`
   - Use `print()` to verify intermediate steps

### **⭐ MEDIUM PRIORITY (Learn Next)**

5. **Advanced GroupBy**
   - Custom aggregation functions
   - `.transform()` vs `.agg()`
   - Named aggregations: `.agg(avg_rating=("rating", "mean"))`

6. **Data Cleaning Pipeline**
   - Systematic approach to handling missing data
   - Detecting and handling outliers
   - Data type conversions

7. **Better Visualization Practices**
   - Choosing the right chart for your data
   - Color theory (not just random colors)
   - Figure size and DPI for publication
   - Legends and annotations

8. **Working with Strings**
   - `.str.` accessor for text operations
   - String splitting, cleaning, regex

### **📚 LOW PRIORITY (Nice to Have)**

9. **Merging and Joining**
   - Combining multiple DataFrames
   - Different types of joins (inner, outer, left, right)

10. **Time Series Analysis**
    - Working with dates
    - Time-based grouping and resampling

11. **Performance Optimization**
    - Vectorization (you're already doing this!)
    - Memory usage optimization

12. **Interactive Visualizations**
    - Plotly (you started this!)
    - Bokeh, Altair

---

## Learning Summary

### **✅ What You Understand Well:**

1. **NumPy Arrays** - You're comfortable with:
   - Basic operations (+, -, *, /)
   - Statistical functions (mean, min, max)
   - Boolean indexing for filtering
   - Mathematical functions (sin, sqrt)

2. **Pandas Basics** - You can:
   - Load CSV files
   - Explore data (head, shape, columns, describe)
   - Filter data with conditions
   - Use value_counts() to summarize data
   - Create new columns

3. **Simple GroupBy** - You understand:
   - Grouping by one column
   - Basic aggregations (count, mean, max)

4. **Basic Matplotlib** - You can create:
   - Bar charts
   - Scatter plots
   - Multiple subplots
   - Basic labels and titles

5. **Data Analysis Workflow** - You followed a logical process:
   - Load data → Explore → Clean → Analyze → Visualize

### **🟡 What You Partially Understand:**

1. **Complex Filtering** - You sometimes get the syntax wrong
   - Need practice with multiple conditions
   - Confusion with `==` vs `=`

2. **Advanced GroupBy** - You used `.agg()` but could go deeper
   - Multiple aggregations work
   - Could learn `.transform()` and custom functions

3. **Data Cleaning** - You handled missing values
   - Good: Used fillna with median
   - Could improve: Systematic approach, checking data quality

4. **Correlation Analysis** - You calculated correlations
   - Good: Used heatmap visualization
   - Could improve: Understanding what correlations mean

5. **Custom Metrics** - You created price_per_rating
   - Good: Logical approach
   - Could improve: More sophisticated formulas, normalization

### **❌ What You Struggle With:**

1. **Syntax Details**
   - Operator precedence (**, /, *)
   - Complete function calls
   - Proper filtering format

2. **Debugging**
   - Not checking if variables are defined
   - Not verifying data before plotting
   - Missing error messages

3. **Code Organization**
   - Too many commented sections
   - Repetitive prints
   - Single-letter variable names (a, k, l)

4. **Advanced Pandas**
   - Merging DataFrames
   - Multi-index operations
   - Apply and transform

5. **Statistical Concepts**
   - When to use log transformation
   - Why square root in formulas
   - Interpreting correlations

### **📊 Your Estimated Skill Level:**

**Overall: Advanced Beginner / Early Intermediate**

| Topic | Level | Notes |
|-------|-------|-------|
| NumPy | Intermediate | Strong foundation, comfortable with basics |
| Pandas - Basics | Intermediate | Good understanding of core operations |
| Pandas - Advanced | Beginner | Need more practice with complex operations |
| Matplotlib | Beginner+ | Can create charts but need polishing |
| Data Cleaning | Beginner+ | Understand concept, need more techniques |
| Data Analysis | Intermediate | Good problem-solving approach |
| Coding Style | Beginner | Need to focus on clean, organized code |

**Strengths:**
- You tackle real-world problems (IPL, FIFA analysis)
- You iterate and improve your code (fixed sqrt issue)
- You explore data thoroughly before analyzing
- You combine multiple tools (NumPy + Pandas + Matplotlib)

**Areas for Growth:**
- Syntax accuracy (double-check before running)
- Code organization and naming
- Advanced Pandas operations
- Statistical understanding

---

## Quick Revision Notes

### **NumPy in 60 Seconds:**
```python
# Create arrays
a = np.array([1,2,3])

# Math operations (applied to all elements)
np.sqrt(a), np.sin(a), a*2, a+b

# Statistics
a.mean(), a.std(), a.min(), a.max(), a.sum()

# Filter with condition
a[a > 5]  # Only elements > 5

# Reshape
a.reshape(3, 4)  # Make it 3 rows, 4 columns
```

### **Pandas in 90 Seconds:**
```python
# Load data
df = pd.read_csv("file.csv")

# Explore
df.head()          # First 5 rows
df.shape           # (rows, columns)
df.columns         # Column names
df.info()          # Data types, missing values
df.describe()      # Statistics summary

# Filter
df[df["column"] == value]           # Single condition
df[(df["A"] > 5) & (df["B"] < 10)]  # Multiple (use & or |)

# Summarize
df["column"].value_counts()  # Count each value
df["column"].unique()        # All unique values

# GroupBy
df.groupby("category")["value"].mean()  # Average per category

# Missing values
df.isnull().sum()                       # Count missing
df.fillna(value)                        # Fill missing
df.dropna()                             # Remove missing

# Create new columns
df["new"] = df["A"] / df["B"]
```

### **Matplotlib in 60 Seconds:**
```python
import matplotlib.pyplot as plt

# Bar chart
plt.figure(figsize=(10, 6))
plt.bar(x_values, y_values, color="blue")
plt.title("Title")
plt.xlabel("X Label")
plt.ylabel("Y Label")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Scatter plot
plt.scatter(x, y, alpha=0.6)

# Multiple plots
plt.subplot(2, 2, 1)  # 2x2 grid, position 1
plt.bar(...)

plt.subplot(2, 2, 2)  # Position 2
plt.scatter(...)
```

### **Key DataFrame Filtering Patterns:**
```python
# Single condition
df[df["team"] == "Mumbai Indians"]

# Multiple conditions (use parentheses!)
df[(df["team"] == "MI") & (df["wins"] > 10)]
df[(df["team"] == "MI") | (df["team"] == "CSK")]

# Greater/less than
df[df["rating"] > 80]

# Multiple values
df[df["team"].isin(["MI", "CSK", "RCB"])]

# String operations
df[df["name"].str.contains("Kohli")]
df[df["name"].str.startswith("A")]
```

### **Common Aggregations:**
```python
# Single column, single aggregation
df.groupby("team")["runs"].mean()

# Single column, multiple aggregations
df.groupby("team")["runs"].agg(["mean", "sum", "max"])

# Multiple columns
df.groupby("team").agg({
    "runs": "mean",
    "wickets": "sum",
    "rating": ["mean", "max"]
})
```

### **Data Cleaning Checklist:**
```python
# 1. Check for missing values
df.isnull().sum()

# 2. See rows with missing values
df[df["column"].isnull()]

# 3. Fill missing values
df["column"].fillna(df["column"].median(), inplace=True)

# 4. Or drop rows with missing values
df.dropna(subset=["important_column"])

# 5. Check data types
df.dtypes

# 6. Convert if needed
df["column"] = df["column"].astype(int)
```

### **Remember These Gotchas:**
1. **Use `&` not `and`** for conditions: `(df["A"] > 5) & (df["B"] < 10)`
2. **Need parentheses** with multiple conditions: `(condition1) & (condition2)`
3. **`inplace=True`** modifies original DataFrame (no need to reassign)
4. **`value_counts()`** automatically sorts (use `.sort_index()` for alphabetical)
5. **`.head()`** default is 5 rows, use `.head(10)` for 10 rows
6. **Missing values:** Use `.median()` for skewed data, `.mean()` for normal data

---

## Final Thoughts

You're making **excellent progress**! You went from basic arrays to analyzing real-world datasets and creating custom metrics. Your approach to solving problems is logical and you're not afraid to tackle complex projects.

**Your biggest strength:** You learn by doing. You jumped into real datasets (IPL, FIFA) instead of just toy examples.

**Your biggest weakness:** Syntax errors and not double-checking code before running.

**Next steps:**
1. Practice DataFrame filtering syntax for 30 minutes (it's your weakest area)
2. Always complete your visualizations (labels, titles, legends)
3. Use more descriptive variable names (not `a`, `k`, `l`)
4. Learn to use `.loc[]` and `.iloc[]` for safer indexing

**Keep going!** You're on the right track. Focus on fixing syntax errors and you'll progress much faster.

---

## Practice Exercises (Do These!)

### **Exercise 1: Filtering Practice**
```python
# Fix these broken filters:
# 1. df[df["team" == "Mumbai Indians"]]  # ❌
# 2. df[df["team"] = "Mumbai Indians"]   # ❌
# 3. df["team"] == "Mumbai Indians"       # ❌

# Correct versions:
# Your answer here...
```

### **Exercise 2: Complete This Visualization**
```python
# Load your FIFA data
df = pd.read_csv("fifa_players.csv")

# Create a scatter plot of rating vs price
# Add proper labels, title, and colors
# Your code here...
```

### **Exercise 3: GroupBy Challenge**
```python
# Using FIFA data:
# 1. Find the top 5 nationalities by average player rating
# 2. Only consider nationalities with at least 20 players
# 3. Show: nationality, count, mean_rating, max_rating

# Your code here...
```

**Try these exercises and you'll see immediate improvement!**

