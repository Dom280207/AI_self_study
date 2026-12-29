import numpy as np

# 1d array
a = np.array([1,2,3,1,1])
a[1] = 10
print(a)
print(a[2])
# 2d array
b = np.array([[1,2,3],[4,5,6],[3,4,5],[4,1,1]])
b[0,:] = [10,12,11]
print(b)

