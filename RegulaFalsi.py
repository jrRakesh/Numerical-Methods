import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
print("False-Postion / Regula Fasli Method")
eqn = input("Enter equation in python : ")
# eqn = "np.exp(x)+np.sin(x)-9"
def f(x):
    try:
        return eval(eqn)
    except (SyntaxError, NameError, TypeError) as e:
        print("Invalid Syntax : ", e)
        return None
a,b = map(float, input("Enter two guesses : ").split())
if(f(a)*f(b))>0:
    print("NO root lies.")
elif abs(f(a)-f(b))< 1e-10:
    print("division by zero error")
else:
    E = float(input("Tolerable Error : "))
    # E = float("1e-10")
    N = int(input("No of iterations : "))
    # N = 100
    A = [] 
    B = []
    i = 1
    while i<=N:
        c = ( a * f(b) - b * f(a) )/(f(b) - f(a))
        B.append([i,a,b,c,f(a),f(b),f(c)])
        A.append(c)
        if abs(f(c))<E:
            break
        if f(a)*f(c)<0:
            b=c
        else:
            a=c
       
        if abs(f(a)-f(b))<1e-10:
            print("Division by zero error")
            break
        i +=1
    if i>N:
        print(f"Solution does not converge in {N} iterations.")
    else:
        table = pd.DataFrame(B, columns=["iterations", "a", "b", "c", "f(a)","f(b)","f(c)"]).to_string(index=False)
        print(table)
        root = c
        print(f"The approximate solution is {root} in {i} iterations.")
        x = np.linspace(-5, +5, 1000)
        y = np.zeros_like(A)
        A=np.array(A)
        plt.plot(x, f(x), label= eqn)
        plt.grid(True)
        plt.scatter(A,f(A))
        # for j in range(len(A)):
        #     plt.text(A[j], 0, str(j+1))
        # plt.scatter(A, y, marker="x")
        plt.legend()
        plt.savefig("RegulaFalsi2.png")
