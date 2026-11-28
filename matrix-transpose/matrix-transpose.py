import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    # Write code here
    A = np.asarray(A)
    x , y = A.shape
    B = np.zeros((y,x), dtype = A.dtype)
    for i in range(x):
        for j in range(y):
            B[j,i] = A[i,j]

    return B
