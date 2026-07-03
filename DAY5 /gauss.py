import numpy as np

n = int(input("Enter the no. of variables : "))
print("Enter the augmented matrix row using space: ")  

A = []
for i in range(n):
    row = list(map(float,input(f"Enter {i+1}th row : ").split()))
    A.append(row)
A = np.array(A, dtype = float)
print("Augmented matrix is : \n", A)

for i in range(n):
    pivot_index = np.argmax(abs(A[i:n,i]))+i
    if pivot_index != i:
        A[[pivot_index, i]] = A[[i, pivot_index]]
    if abs(A[i, i]) == 0:
        print("System is inconsistent!!!")
        exit(0)
    for j in range(i+1, n):
        A[j] = A[j]-A[i]*(A[j][i]/A[i][i])
# print(f"Upper triangular system is : \n{A}")
x = np.zeros(n)

for i in range(n-1, -1, -1):
    S = np.sum(A[i, i+1:n]*x[i+1:n])
    x[i] = (A[i, n]-S)/A[i, i]
for i in range(n):
    print(f"x{i} = {round(x[i], 4)}")