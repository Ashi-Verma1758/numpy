import numpy as np
print("Enter values for matrix A(2*2):")
a= []
for i in range(2):
    row = list(map(int, input(f"enter row {i+1} values seperated by space: ").split()))
    a.append(row)
A = np.array(a)

print("Enter values for matrix B(2*2): ")
b = []
for i in range(2):
    row = list(map(int, input(f"enter row {i+1} values srated by space: ").split()))
    b.append(row)
B= np.array(b)

print("\n Matrix A:")
print(A)
print("\n Matrix B:")
print(B)
print("\nAddition:")
print(A + B)

print("\nSubtraction:")
print(A - B)

print("\nMultiplication:")
print(np.dot(A, B))

print("\nTranspose of Matrix A:")
print(A.T)

print("\nDeterminant of Matrix A:")
print(np.linalg.det(A))