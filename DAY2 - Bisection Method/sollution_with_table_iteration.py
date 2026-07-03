import numpy as np
import pandas as pd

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

    T = []

    while itr <= N:
        c = (a+b)/2 #calculate average
        fc = f(c)
        T.append([itr, a, b, c, fa, fb, fc, abs(a-b)])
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
        table = pd.DataFrame(T, columns=['iteration', 'a', 'b' , 'c', 'f(a)', 'f(b)', 'f(c)', 'Error'])
        print(table.to_string(index = False))
        print(f"Approximate solution in {itr} iteration is {c}.")















