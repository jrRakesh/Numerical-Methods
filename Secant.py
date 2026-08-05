print("Title: TO FIND A REAL ROOT OF A NON-LINEAR EQUATION BY SECANT METHOD USING PYTHON PROGRAMMING LANGUAGE.\n")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

eqn = input("Enter the equation in terms of x using python syntax: ")

def f(x):
    try:
        return eval(eqn)
    except (SyntaxError, NameError, TypeError) as e:
        print("Invalid syntax...!!!",e)
        exit(1)

a, b = map(float, input("Enter two initial guesses: ").split())


if abs(f(b) - f(a)) < 1e-10:                
    print("Division by zero! Choose new guesses!")
else:
    E = float(input("Enter error tolerance: "))
    N = int(input("Enter maximum number of iterations: "))

    A = []       
    B = []        
    i = 1          
    # c_prev = None  

    while i <= N:
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        error = abs(c-b)
        B.append([i, a, b, c, f(a), f(b), f(c),error])
        A.append(c)

        if f(c) == 0:
            break
        elif error < E:
            break
        else:
            a = b
            b = c
        i = i+1
    
    if i > N:
        print(f"Solution does not converge in {N} iterations")
    else:
        table = pd.DataFrame(B, columns=['No. of iterations', 'a', 'b', 'c', 'f(a)', 'f(b)', 'f(c)', 'Error'])
        print(table.to_string(index=False))
        root = c
        print(f"\nThe approx solution is {root} in {i} iterations.")

    x = np.linspace(a - 5, b + 5, 1000)
    A = np.array(A)
    y = np.zeros_like(A)

    plt.plot(x, f(x), label='f(x)', color='b')
    plt.grid(True)
    plt.axhline(0, color='red')
    plt.axvline(0, color='red')

    plt.scatter(A, f(A))

    for j in range(len(A)-1):
        plt.text(A[j], 0, str(j + 1))
 
    plt.scatter(A, y, marker='x')
    plt.legend()
    plt.show()