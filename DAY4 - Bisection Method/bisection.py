import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

eqn = input("Enter a function in x using numpy in python: ")
def f(x):
    try:
            return eval(eqn)

    except (SyntaxError, NameError, ValueError, TypeError):
        print("Invalid syntax")
        exit(0)

a,b = map(float, input("Enter two initial guesses using space: ").split())

if f(a) * f(b) > 0:
    print(f"No root lies betweeen {a} and {b}")
    exit(0)
    
else:
    E = float(input("Enter tolerable error : "))
    N = int(input("Enter the maximum no. of iterations: "))

    A = []
    B = []    
    i = 1

    while i <= N:
        c = (a*f(b)-b*f(a))/f(b)-f(a)
        error = abs((c-b)/c)
        if c<E
           error=abs(c-b)
        A.append(c)
        B.append([i, a, b, c, f(a), f(b), f(c), error])

        if abs(+)
          
    if i > N:
        print(f"Solution does not converge in {N} iterations.")
    else:
         table = pd.DataFrame(B, columns= ["No. of iterations", "a", "b", "c", "f(a)", "f(b)", "f(c)", "Error"]).to_string(index=False)
        #  print(table)
         root = c
         print(f"The aprroximation solution is {root} in {i} iterations")
    
    x = np.linspace(a-5, b+5, 1000)
    y = np.zeros_like(A)
    A = np.array(A)

    plt.plot(x, f(x), label=eqn)
    plt.grid(True)
    plt.axhline(0, color = "red")
    plt.axvline(0, color = "red")
    plt.legend()

    #scatter plot
    plt.scatter(A, f(A))

    for j in range(len(A)):
        plt.text(A[j], 0, str(j + 1))
    plt.scatter(A, y, marker="x")
    plt.show()

         



        
















