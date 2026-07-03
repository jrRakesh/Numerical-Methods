import pandas as pd

A = [1, "Ram", "Bachelor degree", 23, "ram@gmail.com"]
B = [2, "Shyam", "Master degree", 26, "shyam@gmail.com"]
C = [3, "Hari", "Class twelve", 20, "hari@gmail.com"]
D = [1, "Shiva", "Bachelor", 23, "ram@gmail.com"]

concat = A+B+C+D
print(f"The concated list is :\n {concat}\n")
T = []
print(f"Table before append {T}\n")

T.append(A)
T.append(B)
T.append(C)
T.append(D)

table = pd.DataFrame(T, columns=["ID", "Name", "Education", "Age", "Email"]).to_string(index=False)
print(f"Table after append\n {table}")