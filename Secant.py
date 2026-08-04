# Secant Method (corrected)

print("Title: TO FIND A REAL ROOT OF A NON-LINEAR EQUATION BY SECANT METHOD USING PYTHON PROGRAMMING LANGUAGE.\n")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Getting equation
eqn = input("Enter the equation in terms of x using python syntax: ")

def f(x):
    try:
        return eval(eqn)
    except (SyntaxError, NameError, TypeError) as e:
        print("Invalid syntax...!!!",e)
        exit(1)

# Get initial guesses
a, b = map(float, input("Enter two initial guesses: ").split())

# Check if root exists

if abs(f(b) - f(a)) < 1e-10:                 # FIX: abs() so this only fires on a genuine zero-denominator
    print("Division by zero! Choose new guesses!")
else:
    # Get tolerance and max iterations
    E = float(input("Enter error tolerance: "))
    N = int(input("Enter maximum number of iterations: "))

    # Initialize variables
    A = []        # Array to store root approximations
    B = []        # Array to store iteration data
    i = 1          # iteration count
    c_prev = None  # FIX: previous root estimate, used for the new convergence test

    # False Position method iteration
    while i <= N:
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        error = abs(c-b)
        B.append([i, a, b, c, f(a), f(b), f(c),error])
        A.append(c)

        # update interval
        if f(c) == 0:
            break
        elif error < E:
            break
        else:
            a = b
            b = c
        i = i+1
        # # check convergence
        # if abs(f(b) - f(a)) < 1e-10:                       # FIX: abs() added
        #     print("Division by zero! Choose new guess")
        #     exit(1)
        # elif c_prev is not None and abs(c - c_prev) < E:    # FIX: converge on c, not on |a-b|
        #     break
        # else:
        #     c_prev = c
        #     i = i + 1

    # Check convergence status
    if i > N:
        print(f"Solution does not converge in {N} iterations")
    else:
        # Convert iteration data to formatted table
        table = pd.DataFrame(B, columns=['No. of iterations', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', 'Error'])
        print(table.to_string(index=False))
        root = c
        print(f"\nThe approx solution is {root} in {i} iterations.")

    # Visualize
    x = np.linspace(a - 5, b + 5, 1000)
    A = np.array(A)
    y = np.zeros_like(A)

    # Plot the function
    plt.plot(x, f(x), label='f(x)', color='b')
    plt.grid(True)
    plt.axhline(0, color='red')
    plt.axvline(0, color='red')

    # plot root approximations
    plt.scatter(A, f(A))

    # label iteration numbers
    for j in range(len(A)-1):
        plt.text(A[j], 0, str(j + 1))

    # mark x intercepts
    plt.scatter(A, y, marker='x')
    plt.legend()
    plt.show()