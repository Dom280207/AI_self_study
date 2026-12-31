import numpy as np
a = np.ones((3,4))
# print(a.reshape([4,3]))
# b = np.full(4, 12)
# print(np.vstack([a,b,b]))
c = np.full((2,4),11)
d = np.full((2,6), 10)
print(np.hstack([c,d,c]))