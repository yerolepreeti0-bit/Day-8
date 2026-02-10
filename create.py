
# 1D array
import numpy as np
arr = np.array([1,2,3,4,5])
print("1D Numpy Array:",arr)

# 2D array
arr_2d = np.array([[1,2],[3,4]])
print("2D Numpy Array:\n",arr_2d)

#0D,1D,2D,3D Arrays

a = np.array(42)
b = np.array([1,2,3,4,5])
c = np.array([[1,2,3],[4,5,6],[7,8,9]])
d = np.array([[[1,2,3],[4,5,6]],[[1,2,3],[4,5,6]]])
print("\n",a)
print("\n",b)
print("\n",c)
print("\n",d)

print(a.ndim) #0D
print(b.ndim) #1D
print(c.ndim) #2D
print(d.ndim) #3D