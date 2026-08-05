print("LU FACTORIZATION METHOD OF SOLVING SYSTEM OF LINEAR EQUATIONS.\n")
import numpy as np
import pandas as pd
np.printoptions(suppress=True,precision=4)
n = int(input("Enter number of variables in the system: "))
A=[]

for i in range(n):
    row = list(map(float,input(f"Enter the element of {i+1} row: ").split()))
    A.append(row)
    
A = np.array(A)
print("Augmented Matrix is: ")
print(A,"\n")


L = np.zeros((n,n))
U = np.zeros((n,n))

for i in range(n):
    for j in range(n):
        if i==0:
            U[i][j] = A[i][j] 
        
        if i == j:
            L[i][j] = 1 
        
        if (i != j and i<j):
            L[i][j] = 0
            
        if (i != j and i>j):
            U[i][j] = 0
            
        if (j==0 and i>=1):
            L[i][j] = A[i][j]/U[j][j]
            
        s = 0
        for k in range(j):
            if(i>=1 and j>=1 and i<=j):
                s = s + L[i][k] * U[k][j]
        
        if(i>=1 and j>=1 and i<=j):
            U[i][j] = A[i][j] - s
        
        S = 0
        for t in range(j):
            if(i>=1 and j>=1 and i>j):
                S = S + L[i][t]*U[t][j]
            
        if (i>=1 and j>=1 and i>j):
            L[i][j] = (A[i][j] - S)/U[j][j]

print("The Upper triangular matrix is: ")
print(U)

print("\nThe Lower triangular matrix is: ")
print(L)

                
B = A[:,-1]  

V = np.linalg.solve(L,B)

x = np.linalg.solve(U,V)

print("\n The required solution of V is : ")
for i in range(n):
    print(V[i])
    
print("\n The required solution of X is : ")
for i in range(n):
    print(x[i])


        


