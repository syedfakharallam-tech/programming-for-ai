import numpy as np
marks = np.array([78, 85, 91, 66, 88]) 
matrix = np.arange(12).reshape(3,4)
images=np.zeros((2,4,4))
identity=np.eye(4)
value=np.linspace(0,1,10)
print(matrix.size)
print(images.ndim)