import numpy as np

#Simple indexing
arr = np.array([[10,15,20,24,35],[36,17,28,49,10]])
print('2D element on 1st row:',arr[0,1])

# 3D Indexing
arr = np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
print(arr[0,1,2])

#1D Slicing
arr = np.array([19,2,23,41,5,60,71])
print(arr[1 : 5])
print(arr[:4])