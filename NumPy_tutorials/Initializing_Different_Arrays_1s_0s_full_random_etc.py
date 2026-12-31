import numpy as np
# a = np.full((5,6), 19)
# b = np.full(a.shape, 10)
# print(b)
# c = np.random.rand(4,5)
# d = np.random.sample(c.shape)
# e = np.random.randint(low = 1, high = 10,size = [4,5], dtype = "int32")
# print(e)
# f = np.identity(4, dtype = "int32")
# print(f)
# a = [[1,2,3,1], [1,2,3,6]]
# print(np.repeat(a, 3, axis = 1))

# a = np.array([1,2,31,1])
# print(a)
# b = a.copy()
# b[1] = 100
# print(b)
center = np.zeros((3,3), dtype = "int32")
center[1,1] = 9
surround = np.ones((5,5), dtype = "int32")
surround[1:4,1:4] = center
print(surround)
"""1 1 1 1 1 
1 0 0 0 1
1 0 9 0 1
1 0 0 0 1
1 1 1 1 1 """