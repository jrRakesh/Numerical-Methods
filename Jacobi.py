print("TO SOLVE THE SYSTEM OF LINEAR EQUATION BY JACOBI METHOD USING PYTHON PROGRAMMING LANGUAGAE\n")
import pandas as pd
import numpy as np
np.set_printoptions(suppress=True,precision=4)

n = int(input("Enter the number of variables in the system: "))
A=[]
print("Enter the augmented matrix: ")

#Beginning of loop to enter marix
for i in range(n):
    row = list(map(float,input(f"Enter {i+1}th row: ").split()))
    A.append(row)
A=np.array(A,dtype=float)
print(f"Augmented matrix is : \n{A}")

for i in range(n):
    pivot_index  = np.argmax(abs(A[i:n,i]))+i #selection of pivot row 
    if pivot_index != i:
        A[[pivot_index,i]] = A[[i,pivot_index]] # interchange pivot row with ith row
        
print(f"Pivotted augmented matrix: \n {A}")

x = list(map(float,input("Enter initial value using space: ").split()))
E = float(input("Enter tolorance error: "))
N = int(input("Enter maximum no. of iteration: "))

T =[]
itr = 1
while itr<=N:
    x_old = np.copy(x)
    x_new = np.copy(x_old)

    for i in range(n):
        s=0
        for j in range(n):
            if j!=i:
                s = s + A[i][j] * x_old[j]

        x_new[i]=(A[i][-1]-s)/A[i][i]
    error = abs(x_new-x_old)
    T.append([itr]+list(x_new)+list(error))
    x = np.copy(x_new)

    if np.all(error<E):
        break
    itr+=1

if itr>N:
    print(f"Solution does not reached in {itr} iterations.")
else:
    table = pd.DataFrame(T,columns=['Iterations']+[f'x{i}' for i in range(n)]+[f'error{i}' for i in range(n)])
    print(table.to_string(index =False))
    print(f"Required Solution in {itr} iterations : ")
    for i in range(n):
        print(f"x{i} = {round(x[i],4)}")