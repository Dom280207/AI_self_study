import numpy as np
data = np.genfromtxt("NumPy_tutorials/fileforNumPy.txt", delimiter = ',')
data = data.astype('int32')
print(data)