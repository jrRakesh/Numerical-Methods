import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

print("=" *40)
print("Secant Method")
print("=" *40)

eqn = input("Enter the equation in terms of x using python syntax : ")
def f(x):
    try:
        return eval(eqn)
    except (SyntaxError, NameError, TypeError) as e:
        print("Invalid Syntax : ", e)
        return None

x0, x1 = map(float, input("Enter x0 and x1 (separated by space) : ").split())

f0 = f(x0)
f1 = f(x1)

if abs(f0 - f1) < 1e-10:
    print("Division by zero! Choose new guesses.")
    exit
else:
    # E = float(input("Enter tolerable error : "))
    E = float("1e-10")
    N = 100
    # N = int(input("Enter maximum no. of iterations : "))

    A = []
    B = []
    i = 1
    
    while i <= N :
        x2 = (x0 * f1  - x1 * f0)/(f1 - f0)
        f2 = f(x2)
        error = abs(x2 - x1)
        A.append(x2)
        B.append([i, x0, x1, x2, f0, f1, f2, error])

        if f2 == 0:
            break
        elif error < E:
            break
        else:
            x0 = x1
            f0 = f1
            x1 = x2
            f1 = f2
        if abs(f0 - f1) < 1e-10:
            print("Value tends to infinite.")
            break
        i = i + 1
    if i > N:
        print(f"Solution does not converge in {N} iterations.")
    else:
        table = pd.DataFrame(B, columns=(['No. of iterations', 'x0', 'x1', 'x2', 'f(x0)', 'f(x1)', 'f(x2)', 'Error'])).to_string(index=False)
        print(table)

        root = x2
        print(f"The approximate solution is {root} in {i} iterations.")

    x = np.linspace(x0 - 5, x1 + 5, 1000)
    y = np.zeros_like(A)4ww
    A = np.array(A)

    plt.plot(x, f(x), label = 'xsinx - cosx')
    plt.grid(True)
    plt.axhline(0, color = 'red')
    plt.axvline(0, color = 'red')
    plt.scatter(A, f(A))

    for j in range(len(A) - 1):
        plt.text(A[j], 0, str(j + 1))
    
    plt.scatter(A, y, marker="x")
    plt.legend()
    plt.show()

