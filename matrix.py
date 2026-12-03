import numpy as np
A = np.array([[2,1],[1,3]])
b = np.array([5,6])
# shape of A
print('i',A.shape)
#Transpose A
print('ii',A.T)
# Compute A@A
print('iii',A@A)
#solve Ax=b
x=np.linalg.solve(A,b)
print(x)
#verification
verification=np.allclose(A@x,b)
print(verification)


