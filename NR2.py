print("Title: TO FIND A REAL ROOT OF A NON-LINEAR EQUATION BY NEWTON RAPHSON METHOD USING PYTHON PROGRAMMING LANGUAGE.\n")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

#Get two equations
eqn1 = input("Enter the first equation in term of x and y using python syntax: ")

def f(x,y):
    try:
        return eval(eqn1)
    except (SyntaxError,NameError,TypeError) as e:
        print("Invalid Syntxa...!!!")
        exit(1)
        
eqn2 = input("Enter the second equation in term of x and y using python syntax: ")

def g(x,y):
    try:
        return eval(eqn2)
    except (SyntaxError,NameError,TypeError) as e:
        print("Invalid Syntxa...!!!")
        exit(1) 
        
#define the partial derivatives of a function usiong central; difference approximation

#define the partial derivatives of f(x,y) w.r.t x
def fx(f,x,y,h=1e-10):
    return (f(x+h,y)-f(x-h,y))/(2*h)

#define the partial derivatives of f(x,y) w.r.t y
def fy(f,x,y,k=1e-10):
    return (f(x,y+k)-f(x,y-k))/(2*k)

#define the partial derivatives of g(x,y) w.r.t x
def gx(f,x,y,h=1e-10):
    return (g(x+h,y)-g(x-h,y))/(2*h)

#define the partial derivatives of g(x,y) w.r.t y
def gy(g,x,y,k=1e-10):
    return (g(x,y+k)-g(x,y-k))/(2*k)

# Get initial guess
print("Enter an initial guess: x0, y0")
x_input = list(map(float, input().split()))

# Create initial vector
X = np.array([[x_input[0]],
              [x_input[1]]])

# Get tolerance and max iterations
E = float(input("Enter tolerable error: "))
N = int(input("Enter maximum number of iterations: "))

# Initialize variables
X_new = np.copy(X)      # Variable to store new root approximations
T = []                  # Initializing list for iteration data
i = 1                   # Iteration counter

# Newton-Raphson Method Iterations
while i <= N:

    # Current approximations
    x_new = X[0, 0]
    y_new = X[1, 0]

    # Jacobian matrix
    D = np.array([
        [fx(f,x_new, y_new), fy(f,x_new, y_new)],
        [gx(g,x_new, y_new), gy(g,x_new, y_new)]
    ])

    # Check determinant of Jacobian
    if np.linalg.det(D) == 0:
        print("Singular Jacobian! Change initial guess!")
        break

    # Inverse of Jacobian
    Y = np.linalg.inv(D)

    # Function vector
    F = np.array([
        [f(x_new, y_new)],
        [g(x_new, y_new)]
    ])

    # Newton-Raphson formula
    G = np.dot(Y, F)
    X_new = X - G

    # Error
    error = np.abs(X - X_new)

    # Store iteration data
    T.append([
        i,
        x_new,
        y_new,
        X_new[0, 0],
        X_new[1, 0],
        error[0, 0],
        error[1, 0]
    ])

    # Convergence check
    if np.all(error < E):
        break
    else:
        X = X_new
        i += 1

# Check convergence status
if i > N:
    print("Solution does not converge in N iterations")
else:
    table = pd.DataFrame(
        T,
        columns=[
            'No. of iterations',
            'x0', 'y0',
            'x1', 'y1',
            'Error_x', 'Error_y'
        ]
    )

    print(table.to_string(index=False))

    root = (X_new[0, 0], X_new[1, 0])

    print(
        f"\nThe approximate solution is "
        f"x = {root[0]:.10f}, "
        f"y = {root[1]:.10f} "
        f"in {i} iterations."
    )
    