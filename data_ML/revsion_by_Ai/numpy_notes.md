# NumPy Beginner Notes (Keith Galli Tutorial - First 24 mins)

## What is NumPy?

NumPy = Numerical Python
- Used for working with arrays and math
- Much faster than regular Python lists
- Foundation for data science and machine learning

---

## Why NumPy is Better Than Lists

**Python List:**
```python
a = [1, 2, 3]
b = [4, 5, 6]
# Need a loop to add them
```

**NumPy Array:**
```python
import numpy as np
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print(a + b)  # [5 7 9] - No loop needed!
```

---

## Creating Arrays

```python
import numpy as np

# 1D array (like a list)
a = np.array([1, 2, 3])

# 2D array (like a table)
b = np.array([[1, 2, 3],
              [4, 5, 6]])
```

---

## Array Properties

```python
a = np.array([[1, 2, 3], [4, 5, 6]])

a.ndim      # How many dimensions? (1D, 2D, 3D...)
a.shape     # Shape: (2, 3) means 2 rows, 3 columns
a.dtype     # Data type: int32, float64, etc.
a.itemsize  # Size of each number in bytes
a.nbytes    # Total memory used
```

---

## Accessing Elements

**1D Array:**
```python
a = np.array([1, 2, 3, 4])

a[0]      # First element: 1
a[1:3]    # Elements 1 to 2: [2, 3]
```

**2D Array:**
```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])

a[0, 1]   # Row 0, Column 1: 2
a[1, 2]   # Row 1, Column 2: 6
```

**Get entire row or column:**
```python
a[0, :]   # First row: [1, 2, 3]
a[:, 1]   # Second column: [2, 5]
```

**Change values:**
```python
a[1, 1] = 99  # Change middle value to 99
```

---

## Creating Special Arrays

**All zeros:**
```python
np.zeros((2, 3))
# [[0. 0. 0.]
#  [0. 0. 0.]]
```

**All ones:**
```python
np.ones((2, 3))
# [[1. 1. 1.]
#  [1. 1. 1.]]
```

**Fill with a number:**
```python
np.full((2, 2), 7)
# [[7 7]
#  [7 7]]
```

**Copy shape from another array:**
```python
a = np.array([[1, 2], [3, 4]])
np.full_like(a, 4)  # Same shape as 'a', filled with 4
```

**Random numbers:**
```python
np.random.rand(2, 2)           # Random decimals 0-1
np.random.randint(1, 10, size=(3, 3))  # Random integers 1-9
```

**Identity matrix (diagonal 1s):**
```python
np.identity(3)
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
```

---

## Quick Summary

1. **NumPy arrays** are faster than lists
2. Use `np.array()` to create arrays
3. Access with `[row, column]`
4. Use `:` to get all rows or columns
5. Create special arrays with `zeros`, `ones`, `full`, `random`

---

## Practice Tips

- Try creating different arrays
- Practice accessing elements
- Experiment with slicing
- Create random arrays and see what you get
