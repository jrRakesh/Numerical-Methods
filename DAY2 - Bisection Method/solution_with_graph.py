import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def f(x):  #defining function
    return x*x-4*x-10

a,b = 5.0, 6.0 #initial input
fa, fb = f(a), f(b)

if fa*fb > 0:
    print(f"No root lies between {a} and {b}")
    exit(0)

else:
    E = 1e-10 #Error tolerance
    N = 100 #Max no of iteraions
    itr = 1 #initialize iteration

   
    M = []

    while itr <= N:
        c = (a+b)/2 #calculate average
        fc = f(c)
        M.append(c)

        if f(c) == 0:
            break
        elif fa*fc < 0:
            b = c
            fc = fc
        else:
            a = c
            fa = fc
        error = abs(a-b)
        if error < E :
            break
        else:
            itr += 1
    if itr > N:
        print(f"Solution is not reached in {N} iterations!")
    else:
        
        print(f"Approximate solution in {itr} iteration is {c}.")
        x = np.linspace(a-10, b+10, 1000)
        M =set_ylabel('y-axis')
        ax.set_title('Graph')
        ax.legend(loc = 'upper right')

        plt.show() np.array(M)
        y = np.zeros_like(M)
        fig,ax = plt.subplots(figsize = (8,4))
        ax.plot(x, f(x), label ='f(x)', color = 'r', linestyle = ':')
        ax.axhline(0, color = 'g')
        ax.axvline(0, color = 'tomato')

        for i, v in enumerate(M):
            plt.text(v,0,str(i+1))
        ax.grid(True)
        ax.set_xlabel('x-axis')
        ax.

        














