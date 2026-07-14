
# ============================================================
# MATPLOTLIB COMPLETE REVIEW GUIDE
# Run each cell with Shift+Enter
# ============================================================
# %%
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

print("=" * 60)
print("MATPLOTLIB REVIEW - Data Visualization")
print("=" * 60)

# %%
# ============================================================
# PART 1: BASIC BAR CHART
# ============================================================
print("\n[PART 1] Basic Bar Chart")
print("=" * 60)

# Sample data
teams = ["MI", "CSK", "KKR", "RCB", "DC"]
wins = [109, 95, 92, 85, 78]

# Create bar chart
plt.figure(figsize=(8, 5))
plt.bar(teams, wins, color="blue")
plt.title("IPL Teams by Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()

print("Code:")
print("""
plt.figure(figsize=(8, 5))    # Create figure (width, height)
plt.bar(teams, wins)          # Create bars (x, y)
plt.title("Title")            # Add title
plt.xlabel("X Label")         # Label x-axis
plt.ylabel("Y Label")         # Label y-axis
plt.show()                    # Display chart
""")


# %%
# ============================================================
# PART 2: CUSTOMIZING COLORS
# ============================================================
print("\n[PART 2] Customizing Colors")
print("=" * 60)

# Different color options
plt.figure(figsize=(10, 4))

# Subplot 1: Single color
plt.subplot(1, 3, 1)
plt.bar(teams, wins, color="skyblue")
plt.title("Single Color")

# Subplot 2: Different color
plt.subplot(1, 3, 2)
plt.bar(teams, wins, color="coral")
plt.title("Coral Color")

# Subplot 3: Multiple colors
plt.subplot(1, 3, 3)
colors = ["red", "blue", "green", "orange", "purple"]
plt.bar(teams, wins, color=colors)
plt.title("Multiple Colors")

plt.tight_layout()
plt.show()

print("Color options:")
print("  color='blue', 'red', 'green', 'pink', 'skyblue', 'coral'")
print("  color=['red', 'blue', 'green']  # Different color per bar")

# import matplotlib.pyplot as plt

# teams = ["MI", "CSK", "KKR"]
# wins = [109, 95, 92]

# plt.figure(figsize=(12, 4))

# # First chart (position 1)
# plt.subplot(1, 3, 1)
# plt.bar(teams, wins, color="blue")
# plt.title("Chart 1")

# # Second chart (position 2)
# plt.subplot(1, 3, 2)
# plt.bar(teams, wins, color="red")
# plt.title("Chart 2")

# # Third chart (position 3)
# plt.subplot(1, 3, 3)
# plt.bar(teams, wins, color="green")
# plt.title("Chart 3")

# plt.tight_layout()
# plt.show()



# %%
# ============================================================
# PART 3: FIGURE SIZE AND LAYOUT
# ============================================================
print("\n[PART 3] Figure Size and Layout")
print("=" * 60)

# Small figure
plt.figure(figsize=(6, 3))
plt.bar(teams, wins, color="lightgreen")
plt.title("Small Figure (6x3)")
plt.show()

# Large figure
plt.figure(figsize=(12, 6))
plt.bar(teams, wins, color="lightblue")
plt.title("Large Figure (12x6)")
plt.show()

print("figsize=(width, height) in inches")
print("  (8, 5)  → Standard size")
print("  (10, 5) → Wide chart")
print("  (6, 8)  → Tall chart")


# %%
# ============================================================
# PART 4: ROTATING LABELS
# ============================================================
print("\n[PART 4] Rotating Labels")
print("=" * 60)

long_names = ["Mumbai Indians", "Chennai Super Kings", 
              "Kolkata Knight Riders", "Royal Challengers Bangalore"]
values = [109, 95, 92, 85]

plt.figure(figsize=(10, 5))

# Without rotation (labels overlap!)
plt.subplot(1, 2, 1)
plt.bar(long_names, values, color="orange")
plt.title("Without Rotation (Bad)")

# With rotation (readable!)
plt.subplot(1, 2, 2)
plt.bar(long_names, values, color="green")
plt.xticks(rotation=45)  # Rotate 45 degrees
plt.title("With Rotation (Good)")

plt.tight_layout()
plt.show()

print("plt.xticks(rotation=45)  → Rotate x-axis labels")
print("Common angles: 0, 45, 90")


# %%
# ============================================================
# PART 5: HORIZONTAL BAR CHART
# ============================================================
print("\n[PART 5] Horizontal Bar Chart")
print("=" * 60)

plt.figure(figsize=(8, 5))
plt.barh(teams, wins, color="purple")  # barh = horizontal
plt.title("Horizontal Bar Chart")
plt.xlabel("Wins")
plt.ylabel("Team")
plt.show()

print("plt.barh(y, x) → Horizontal bars")
print("Good for long labels!")


# %%
# ============================================================
# PART 6: ADDING GRID
# ============================================================
print("\n[PART 6] Adding Grid")
print("=" * 60)

plt.figure(figsize=(10, 5))

# Without grid
plt.subplot(1, 2, 1)
plt.bar(teams, wins, color="teal")
plt.title("Without Grid")

# With grid
plt.subplot(1, 2, 2)
plt.bar(teams, wins, color="teal")
plt.grid(axis='y', alpha=0.3)  # Add horizontal grid lines
plt.title("With Grid")

plt.tight_layout()
plt.show()

print("plt.grid(axis='y', alpha=0.3)")
print("  axis='y'  → Horizontal lines")
print("  axis='x'  → Vertical lines")
print("  alpha=0.3 → Transparency (0=invisible, 1=solid)")


# %%
# ============================================================
# PART 7: PLOTTING PANDAS DATA
# ============================================================
print("\n[PART 7] Plotting Pandas Data")
print("=" * 60)

# Create sample DataFrame
df = pd.DataFrame({
    "Team": ["MI", "CSK", "KKR", "RCB", "DC"],
    "Wins": [109, 95, 92, 85, 78]
})

print("DataFrame:")
print(df)
print()

# Method 1: Using plt.bar()
plt.figure(figsize=(10, 5))
plt.bar(df["Team"], df["Wins"], color="dodgerblue")
plt.title("Method 1: plt.bar()")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()

# Method 2: Using DataFrame.plot()
plt.figure(figsize=(10, 5))
df.plot(x="Team", y="Wins", kind="bar", color="crimson", legend=False)
plt.title("Method 2: df.plot()")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()

print("Two ways to plot:")
print("  1. plt.bar(df['x'], df['y'])")
print("  2. df.plot(x='col1', y='col2', kind='bar')")


# %%
# ============================================================
# PART 8: PLOTTING VALUE_COUNTS()
# ============================================================
print("\n[PART 8] Plotting value_counts() Results")
print("=" * 60)

# Create sample data
matches = pd.DataFrame({
    "Winner": ["MI", "CSK", "MI", "RCB", "MI", "CSK", "MI", "KKR", "MI"]
})

# Count wins
win_counts = matches["Winner"].value_counts()
print("Win counts:")
print(win_counts)
print()

# Plot it
plt.figure(figsize=(8, 5))
plt.bar(win_counts.index, win_counts.values, color="gold")
plt.title("Wins by Team")
plt.xlabel("Team")
plt.ylabel("Number of Wins")
plt.show()

print("Pattern:")
print("  counts = df['column'].value_counts()")
print("  plt.bar(counts.index, counts.values)")


# %%
# ============================================================
# PART 9: TOP N VALUES
# ============================================================
print("\n[PART 9] Plotting Top N Values")
print("=" * 60)

# Create larger dataset
np.random.seed(42)
teams_list = ["MI", "CSK", "KKR", "RCB", "DC", "SRH", "KXIP", "RR"]
winners = np.random.choice(teams_list, size=100)
df_matches = pd.DataFrame({"Winner": winners})

# Get top 5
top5 = df_matches["Winner"].value_counts().head(5)

plt.figure(figsize=(10, 5))
plt.bar(top5.index, top5.values, color="steelblue")
plt.title("Top 5 Teams by Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.show()

print("Get top N:")
print("  top5 = df['col'].value_counts().head(5)")
print("  plt.bar(top5.index, top5.values)")


# %%
# ============================================================
# PART 10: COMPLETE EXAMPLE - IPL ANALYSIS
# ============================================================
print("\n[PART 10] Complete Example - IPL Analysis")
print("=" * 60)

# Simulate IPL data
np.random.seed(42)
ipl_data = pd.DataFrame({
    "Season": np.random.choice([2017, 2018, 2019], size=50),
    "Winner": np.random.choice(["MI", "CSK", "KKR", "RCB"], size=50),
    "City": np.random.choice(["Mumbai", "Chennai", "Kolkata", "Bangalore"], size=50)
})

print("Sample IPL data:")
print(ipl_data.head())
print()

# Analysis 1: Top winners
print("Top 3 winners:")
top_winners = ipl_data["Winner"].value_counts().head(3)
print(top_winners)

plt.figure(figsize=(10, 5))
plt.bar(top_winners.index, top_winners.values, color="navy")
plt.title("Top 3 IPL Winners")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.grid(axis='y', alpha=0.3)
plt.show()

# Analysis 2: Matches per city
print("\nMatches per city:")
city_counts = ipl_data["City"].value_counts()
print(city_counts)

plt.figure(figsize=(10, 5))
plt.bar(city_counts.index, city_counts.values, color="darkgreen")
plt.title("Matches Hosted by City")
plt.xlabel("City")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# %%
# ============================================================
# PART 11: COMMON MISTAKES TO AVOID
# ============================================================
print("\n[PART 11] Common Mistakes to Avoid")
print("=" * 60)

print("""
❌ WRONG:
plt.bar(top_teams.index, [1,2,3,4,5])
   Using fake numbers instead of actual values!

✅ CORRECT:
plt.bar(top_teams.index, top_teams.values)
   Use the actual data values


❌ WRONG:
plt.bar(df["winner"].value_counts())
   Missing y-values!

✅ CORRECT:
counts = df["winner"].value_counts()
plt.bar(counts.index, counts.values)


❌ WRONG:
plt.figure(figsize=(10, 5))
plt.bar(teams, wins)
# Forgot plt.show()!

✅ CORRECT:
plt.figure(figsize=(10, 5))
plt.bar(teams, wins)
plt.show()  # Don't forget this!


❌ WRONG:
plt.bar(teams, wins, clour="blue")
   Typo: clour → color

✅ CORRECT:
plt.bar(teams, wins, color="blue")
""")


# %%
# ============================================================
# PART 12: QUICK REFERENCE CHEAT SHEET
# ============================================================
print("\n[PART 12] Quick Reference Cheat Sheet")
print("=" * 60)

print("""
BASIC STRUCTURE:
  plt.figure(figsize=(10, 5))    Create figure
  plt.bar(x, y, color="blue")    Create bars
  plt.title("Title")             Add title
  plt.xlabel("X Label")          Label x-axis
  plt.ylabel("Y Label")          Label y-axis
  plt.show()                     Display

CUSTOMIZATION:
  color="blue"                   Single color
  color=["red", "blue"]          Multiple colors
  plt.xticks(rotation=45)        Rotate labels
  plt.grid(axis='y', alpha=0.3)  Add grid
  plt.tight_layout()             Fix spacing

CHART TYPES:
  plt.bar(x, y)                  Vertical bars
  plt.barh(y, x)                 Horizontal bars

PLOTTING PANDAS:
  counts = df["col"].value_counts()
  plt.bar(counts.index, counts.values)

COMMON PATTERN:
  # Get data
  top5 = df["winner"].value_counts().head(5)
  
  # Plot it
  plt.figure(figsize=(10, 5))
  plt.bar(top5.index, top5.values, color="blue")
  plt.title("Top 5 Winners")
  plt.xlabel("Team")
  plt.ylabel("Wins")
  plt.xticks(rotation=45)
  plt.tight_layout()
  plt.show()
""")

print("\n" + "=" * 60)
print("MATPLOTLIB REVIEW COMPLETE!")
print("Practice by visualizing your Pandas data")
print("=" * 60)
