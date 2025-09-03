# Demonstration of Broadcasting in NumPy
import numpy as np

a = np.array([[1, 2, 3], 
              [4, 5, 6]]
            ) # 2x3 array

b = np.array([10, 20, 30])           # 1x3 array

c = a + b  # Broadcasting happens here
d = a * b  # Broadcasting happens here

print("Shape of array a:", np.shape(a))
print("Shape of array b:", np.shape(b))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("# of dimensions of array a:", a.ndim)
print("# of dimensions of array b:", b.ndim)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Size or number of elements in array a:", a.size)
print("Size or number of elements in array b:", b.size)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Array a:\n", a)
print("Array b:\n", b)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Result of a + b (with broadcasting):\n", c)
print("Shape of result array c:", np.shape(c))
print("# of dimensions of result array c:", c.ndim)
print("Size or number of elements in result array c:", c.size)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Result of a * b (with broadcasting):\n", d)
print("Shape of result array d:", np.shape(d))
print("# of dimensions of result array d:", d.ndim)
print("Size or number of elements in result array d:", d.size)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")