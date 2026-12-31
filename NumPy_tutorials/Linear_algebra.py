import numpy as np
a = np.ones((4,3))
b = np.full((3,5), 10, dtype = "int32")
print(np.matmul(a,b))
