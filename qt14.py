x = []
y = [0] * 10

for i in range(10):
    valor = int(input(f"X[{i}]: "))
    x.append(valor)

for i in range(10):
    y[9 - i] = x[i]

print("Vetor X:", x)
print("Vetor Y:", y)