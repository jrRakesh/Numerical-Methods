import numpy as np
np.set_printoptions(suppress=True, precision=4)
n = int(input("Enter the no. of variables : "))
print("Enter the augmented matrix row using space: ")  

A = []
for i in range(n):
    row = list(map(float,input(f"Enter {i+1}th row : ").split()))
    A.append(row)
A = np.array(A, dtype = float)
print("Augmented matrix is : \n", A)

for i in range(n):
    if abs(A[i, i]) == 0:
        for j in range(i+1, n):
            if A[j][i] != 0:
                A[[i, j]] = A[[j, i]]
                break
    if A[i, i]  == 0:
        print("System is inconsisten.")
        exit(0)
    if A[i, i] != 0:
        A[i] = A[i]/A[i, i]
    for j in range(n):
        if j != i and A[j, i] != 0:
            A[j] = A[j] - A[j,i]*A[i]
print("The normal matrix is : \n", A)

x = np.zeros(n)

for i in range(n-1, -1, -1):
    S = np.sum(A[i, i+1:n]*x[i+1:n])
    x[i] = (A[i, n]-S)/A[i, i]
for i in range(n):
    print(f"x{i} = {round(x[i], 4)}")
