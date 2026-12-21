# Lab 09 · NumPy warm-up  
# Run from the Lab09 folder:  python numpy_warmup.py

import numpy as np

# W1. A list and an array behave differently.
values = [1.0, 2.0, 3.0]
print(values * 2)            # [1.0, 2.0, 3.0, 1.0, 2.0, 3.0]  (list repeated)
a = np.array(values)
print(a * 2)                 # [2. 4. 6.]                      (every element doubled)
print(a * 1000)              # [1000. 2000. 3000.]
print(a + a)                 # [2. 4. 6.]

# W2. One number from many.
print(len(a))                # 3
print(np.mean(a))            # 2.0
print(np.std(a))             # 0.816...  = sqrt(((1-2)**2 + 0 + (3-2)**2) / 3)

# W3. Pick elements by position.
print(a[0], a[-1])           # 1.0 3.0
print(a[:2])                 # [1. 2.]

# W4. Pick elements with a True/False mask.
big = a > 1.5
print(big)                   # [False  True  True]
print(a[big])                # [2. 3.]
print(big.sum())             # 2  (True counts as 1)

# W5. A table is a 2D array: [row, column].
table = np.array([
    [2004.1, 0.51, 1.08],
    [2004.2, 0.50, 1.09],
    [2004.3, 0.49, 1.10],
])
print(table.shape)           # (3, 3)
print(table[:, 0])           # first column: [2004.1 2004.2 2004.3]
print(table[1, :])           # second row:  [2004.2 0.5 1.09]

# W6. Fit a straight line.
t = np.array([0.0, 1.0, 2.0])
x = np.array([1.0, 3.0, 5.0])
slope, intercept = np.polyfit(t, x, 1)
print(slope, intercept)      # 2.0 1.0  (x = 2t + 1)
