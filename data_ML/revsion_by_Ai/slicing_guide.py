# %%
# COMPLETE GUIDE TO NUMPY SLICING
# Run each cell with Shift+Enter to see examples

import numpy as np

# %%
# ============================================================
# PART 1: BASIC SLICING SYNTAX
# ============================================================
print("BASIC SLICING SYNTAX: [start:stop:step]")
print("=" * 60)

arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print("Original array:", arr)
print()

# Basic slicing
print("arr[2:5]    →", arr[2:5])      # Elements 2, 3, 4 (stop is exclusive)
print("arr[:4]     →", arr[:4])       # First 4 elements (0 to 3)
print("arr[5:]     →", arr[5:])       # From index 5 to end
print("arr[:]      →", arr[:])        # All elements (copy)
print()

# Step slicing
print("arr[::2]    →", arr[::2])      # Every 2nd element (0, 2, 4, 6, 8)
print("arr[1::2]   →", arr[1::2])     # Every 2nd starting from 1
print("arr[::3]    →", arr[::3])      # Every 3rd element
print()

# Negative indices
print("arr[-3:]    →", arr[-3:])      # Last 3 elements
print("arr[:-2]    →", arr[:-2])      # All except last 2
print("arr[::-1]   →", arr[::-1])     # Reverse the array!


# %%
# ============================================================
# PART 2: 2D ARRAY SLICING
# ============================================================
print("\n2D ARRAY SLICING: [row_slice, col_slice]")
print("=" * 60)

grid = np.array([[1,  2,  3,  4],
                 [5,  6,  7,  8],
                 [9,  10, 11, 12],
                 [13, 14, 15, 16]])

print("Original grid:")
print(grid)
print()

# Get specific rows
print("grid[1, :]     → Row 1 (all columns)")
print(grid[1, :])
print()

print("grid[:, 2]     → Column 2 (all rows)")
print(grid[:, 2])
print()

# Get ranges
print("grid[1:3, :]   → Rows 1-2 (all columns)")
print(grid[1:3, :])
print()

print("grid[:, 1:3]   → All rows, columns 1-2")
print(grid[:, 1:3])
print()

# Get sub-matrix
print("grid[1:3, 1:3] → 2x2 center square")
print(grid[1:3, 1:3])
print()


# %%
# ============================================================
# PART 3: SLICING vs FANCY INDEXING
# ============================================================
print("\nSLICING vs FANCY INDEXING")
print("=" * 60)

matrix = np.array([[10, 20, 30, 40],
                   [50, 60, 70, 80],
                   [90, 100, 110, 120],
                   [130, 140, 150, 160]])

print("Original matrix:")
print(matrix)
print()

# SLICING - Gets a rectangular block
print("SLICING: matrix[1:3, 1:3]")
print("Gets rows 1-2, columns 1-2 (a 2x2 block)")
print(matrix[1:3, 1:3])
print()

# FANCY INDEXING - Gets specific elements
print("FANCY INDEXING: matrix[[1,2], [1,2]]")
print("Gets elements at (1,1) and (2,2) - diagonal!")
print(matrix[[1,2], [1,2]])
print()

print("⚠️ NOTICE THE DIFFERENCE!")
print("Slicing → rectangular block")
print("Fancy indexing → specific coordinates")


# %%
# ============================================================
# PART 4: ADVANCED SLICING TRICKS
# ============================================================
print("\nADVANCED SLICING TRICKS")
print("=" * 60)

big_grid = np.arange(1, 26).reshape(5, 5)
print("5x5 grid:")
print(big_grid)
print()

# Every other row and column
print("big_grid[::2, ::2] → Every 2nd row AND column")
print(big_grid[::2, ::2])
print()

# Skip first and last row/column
print("big_grid[1:-1, 1:-1] → Remove border")
print(big_grid[1:-1, 1:-1])
print()

# Reverse rows
print("big_grid[::-1, :] → Flip upside down")
print(big_grid[::-1, :])
print()

# Reverse columns
print("big_grid[:, ::-1] → Flip left-right")
print(big_grid[:, ::-1])
print()


# %%
# ============================================================
# PART 5: COMMON SLICING PATTERNS
# ============================================================
print("\nCOMMON SLICING PATTERNS")
print("=" * 60)

data = np.arange(1, 17).reshape(4, 4)
print("4x4 array:")
print(data)
print()

print("First row:        data[0, :]")
print(data[0, :])
print()

print("Last row:         data[-1, :]")
print(data[-1, :])
print()

print("First column:     data[:, 0]")
print(data[:, 0])
print()

print("Last column:      data[:, -1]")
print(data[:, -1])
print()

print("Top-left 2x2:     data[:2, :2]")
print(data[:2, :2])
print()

print("Bottom-right 2x2: data[-2:, -2:]")
print(data[-2:, -2:])
print()

print("Middle 2x2:       data[1:3, 1:3]")
print(data[1:3, 1:3])
print()


# %%
# ============================================================
# PART 6: SLICING RULES SUMMARY
# ============================================================
print("\nSLICING RULES SUMMARY")
print("=" * 60)
print("""
SYNTAX: array[start:stop:step]

1. start  → Where to begin (inclusive)
2. stop   → Where to end (EXCLUSIVE!)
3. step   → How many to skip

DEFAULTS:
- start defaults to 0
- stop defaults to end
- step defaults to 1

EXAMPLES:
arr[2:5]   → indices 2, 3, 4 (NOT 5!)
arr[:3]    → indices 0, 1, 2
arr[::2]   → every 2nd element
arr[::-1]  → reverse

2D ARRAYS:
arr[row_slice, col_slice]

arr[1:3, 2:4]  → rows 1-2, columns 2-3
arr[::2, ::2]  → every 2nd row and column
arr[:, 0]      → all rows, first column
arr[0, :]      → first row, all columns

NEGATIVE INDICES:
-1 → last element
-2 → second to last
arr[-3:] → last 3 elements
""")


# %%
# ============================================================
# PRACTICE EXERCISES
# ============================================================
print("\nPRACTICE EXERCISES")
print("=" * 60)

practice = np.arange(1, 26).reshape(5, 5)
print("Practice array:")
print(practice)
print()

print("Try these yourself:")
print("1. Get the middle 3x3 square")
print("2. Get every other row")
print("3. Get the last 2 columns")
print("4. Get the diagonal (hint: use fancy indexing)")
print("5. Reverse the entire array")
print()

# Solutions (uncomment to check)
# print("Solution 1:", practice[1:4, 1:4])
# print("Solution 2:", practice[::2, :])
# print("Solution 3:", practice[:, -2:])
# print("Solution 4:", practice[[0,1,2,3,4], [0,1,2,3,4]])
# print("Solution 5:", practice[::-1, ::-1])
