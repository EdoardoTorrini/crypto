import numpy as np

v = np.array([2, 6, 3])
w = np.array([1, 0, 0])
u = np.array([7, 7, 2])

# np.dot perform the inner product (dot product) which takes two vector and returns a scalar
# v * w = a con v, w in V e a in F -> w * w = (a, b) * (c, d) = a * c + b * d
res = 3 * np.dot(2 * v -w, 2 * u)
print(f"{res = }")
