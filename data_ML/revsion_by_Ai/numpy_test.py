# NumPy Challenge Test - Moderate to Tough
# Complete each challenge. Use Shift+Enter to run each cell!

# %%
import numpy as np

print("=" * 60)
print("NUMPY CHALLENGE TEST")
print("=" * 60)

# %%
# ============================================================
# CHALLENGE 1: Array Creation Mystery (Easy-Medium)
# ============================================================
print("\n[CHALLENGE 1] Array Creation Mystery")
print("Create a 4x5 array filled with the number 42")
print("Then change ONLY the corners to 0")
print("Expected output:")
print("[[0 42 42 42 0]")
print(" [42 42 42 42 42]")
print(" [42 42 42 42 42]")
print(" [0 42 42 42 0]]")

# YOUR CODE HERE:
import numpy as np
arr1 = np.full((4,5),42)

arr1[0,0]=0
arr1[0,4]=0
arr1[3,0]=0
arr1[3,4]=0



print(arr1)
# print(arr1)  # Uncomment to test


# %%
# ============================================================
# CHALLENGE 2: Slicing Puzzle (Medium)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 2] Slicing Puzzle")
mystery_array = np.array([[10, 20, 30, 40],
                          [50, 60, 70, 80],
                          [90, 100, 110, 120],
                          [130, 140, 150, 160]])

print("Given array:")
print(mystery_array)
print("\nExtract ONLY the center 2x2 square:")
print("Expected: [[60, 70], [100, 110]]")
mystery_array[]


# YOUR CODE HERE:
print(mystery_array[[1:3],[1:3]])
print(mystery_array[1:3, 1:3])


print("\nYour answer:")
# print(center)  # Uncomment to test


# %%
# ============================================================
# CHALLENGE 3: Random Array Analysis (Medium)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 3] Random Array Analysis")
print("Create a 5x5 array of random integers between 10 and 50")
print("Then find:")
print("  a) The maximum value in each row")
print("  b) The minimum value in each column")
print("  c) Replace all values > 30 with 999")

# YOUR CODE HERE:
random_arr = np.random.randint(10,51,size=(5,5))
print(random_arr)  # Create the random array
max_per_row =random_arr.max[1:] 
np.max
min_per_col = None  # Find min in each column
# Replace values > 30 with 999

print("\nYour random array:")
# print(random_arr)

k=[]
temp1=0

for i in range(l[0]):
    for j in range(l[0]):
      
        if(random_arr[i,j]>temp1):
            temp1=random_arr[i,j]
           
    k.append(temp1)       


# print(max_per_row)
print(k)
# print(min_per_col)
c=random_arr>30
l=random_arr.shape
k=list(l)

for i in range(l[0]):
    for j in range(l[0]):
        if(c[i,j]==1):
           
            random_arr[i,j]=999

print(random_arr)
# print(random_arr)


# %%
# ============================================================
# CHALLENGE 4: Shape Manipulation (Medium-Hard)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 4] Shape Manipulation")
print("Create an array: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]")
print("Reshape it into a 3x4 matrix")
print("Then extract the LAST column")
print("Expected last column: [4, 8, 12]")

# YOUR CODE HERE:
arr4 = None  # Create and reshape
last_col = None  # Extract last column

print("\nReshaped array:")
# print(arr4)
print("Last column:")
# print(last_col)


# %%
# ============================================================
# CHALLENGE 5: Identity Matrix Modification (Hard)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 5] Identity Matrix Modification")
print("Create a 5x5 identity matrix")
print("Then create a 'border' of 1s around the edges")
print("Expected output:")
print("[[1. 1. 1. 1. 1.]")
print(" [1. 1. 0. 1. 1.]")
print(" [1. 0. 1. 0. 1.]")
print(" [1. 1. 0. 1. 1.]")
print(" [1. 1. 1. 1. 1.]]")

# YOUR CODE HERE:
arr5 = np.identity(5)
arr5[0,:]=1
arr5[:,0]=1
arr5[4,:]=1
arr5[:,4]=1

# i don know how i get the dognal other ti change 



print(arr5)
# print(arr5)


# %%
# ============================================================
# CHALLENGE 6: Advanced Slicing (Hard)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 6] Advanced Slicing")
grid = np.arange(1, 26).reshape(5, 5)
print("Given 5x5 grid:")
print(grid)
print("\nExtract every OTHER row and every OTHER column")
print("Expected: [[1, 3, 5], [11, 13, 15], [21, 23, 25]]")

# YOUR CODE HERE:
print(grid[range(2,3,2)])
result = grid

print("\nYour answer:")
# print(result)


# %%
# ============================================================
# CHALLENGE 7: Real-World Problem (Hard)
# ============================================================
print("\n" + "=" * 60)
print("[CHALLENGE 7] Real-World Problem - Grade Calculator")
print("You have test scores for 4 students across 3 tests:")
scores = np.array([[85, 90, 78],
                   [92, 88, 95],
                   [70, 75, 80],
                   [88, 92, 85]])
print(scores)
print("\nCalculate:")
print("  a) Average score for each student")
print("  b) Average score for each test")
print("  c) Which student has the highest average?")
print("  d) Create a new array where scores < 80 become 80 (grade bump!)")

# YOUR CODE HERE:
student_avg = None  # Average per student (hint: axis parameter)
test_avg = None  # Average per test
highest_student = None  # Index of student with highest average
bumped_scores = None  # Copy of scores with < 80 changed to 80

print("\nStudent averages:")
# print(student_avg)
print("Test averages:")
# print(test_avg)
print("Highest performing student (index):")
# print(highest_student)
print("Scores after grade bump:")
# print(bumped_scores)


# %%
# ============================================================
# BONUS CHALLENGE: Pattern Creation (Very Hard)
# ============================================================
print("\n" + "=" * 60)
print("[BONUS] Pattern Creation")
print("Create this checkerboard pattern (5x5):")
print("[[0 1 0 1 0]")
print(" [1 0 1 0 1]")
print(" [0 1 0 1 0]")
print(" [1 0 1 0 1]")
print(" [0 1 0 1 0]]")
print("\nHint: Think about patterns in row+column indices")

# YOUR CODE HERE:
checkerboard =np.zeros((5,5))
for i in range(5):
    for j in range(5):
        if((i+j)%2!=0):
            checkerboard[i,j]=1
print(checkerboard)
# print(checkerboard)


print("\n" + "=" * 60)
print("TEST COMPLETE!")
print("Uncomment the print statements to check your answers")
print("=" * 60)
