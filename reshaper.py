import numpy as np

# Create a 1D array with values 0 to 23
data = np.arange(24)

# Reshape into (4, 3, 2)
reshaped = data.reshape(4, 3, 2)

# Transpose to get shape (4, 2, 3)
transposed = reshaped.transpose(0, 2, 1)

# Output
print("Final Shape:", transposed.shape)
print("\nFinal Array:\n", transposed)