print("Title: TO FIND A REAL ROOT OF A NON-LINEAR EQUATION BY NEWTON-RAPSON METHOD USING PYTHON PROGRAMMING LANGUAGE.\n")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

eqn = input("Enter euation in term of x using python syntax: ")

def f(x):
    try:
        return eval(eqn,{"np": np, "x": x})
    except(SyntaxError,NameError,TypeError) as e:
        print("Invalid Syntax!!!!")
        exit(1)
        
def df(f,x,h=1e-10):
    return (f(x+h)-f(x-h))/(2*h)

x0 = float(input("Enter an initial guess: "))
if df(f,x0)==0:
    print("Division by zero! Choose new guess...!")
else:
    E = float(input("Enter tolorance error: "))
    N = int(input("Enter maximum no. of iterations: "))
    
    A=[]
    B=[]
    i = 1
    
    while(i<=N):
        x1 = x0 - f(x0)/df(f,x0)
        error = abs(x1-x0)
        A.append(x1)
        B.append([i,x0,x1,f(x0),f(x1),df(f,x1),error])
        
        if f(x1) == 0:
            break
        elif error<E:
            break
        else:
            x0 = x1
        i+=1
    if i > N:
        print("Solution does not converge in N iterations..")
    else:
        table = pd.DataFrame(B,columns=['No of Iterations ', 'x0','x1','f(x0)','f(x1)','df(f,x1)','Error'])
        print(table.to_string(index = False))
        root = x1
        print(f"The approximate solution is {root} in {i} iterations..")
    
    x = np.linspace(x0-5,x0+5,1000)
    A = np.array(A)
    y = np.zeros_like(A)
    
    plt.plot(x,f(x),label='f(x)',color='b')
    plt.grid(True)
    plt.axhline(0, color='red')
    plt.axvline(0, color='red')
    
    plt.scatter(A,f(A))
    
    for j in range(len(A)):
        plt.text(A[j], 0, str(j + 1))
        
    plt.scatter(A, y, marker='x')
    plt.legend()
    plt.show()
    