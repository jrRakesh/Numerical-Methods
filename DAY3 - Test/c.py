import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.1, 5, 100)
y = x*np.log10(x)

plt.plot(x, y, linestyle = ":", label = "xlog10(x)")
plt.axhline(0, color="green")
plt.axvline(0, color="green")
plt.xlabel("x")
plt.ylabel("xlog10(x)")
plt.title("Graph for x and xlog10(x)")
plt.grid(True)
plt.legend()
plt.show()


