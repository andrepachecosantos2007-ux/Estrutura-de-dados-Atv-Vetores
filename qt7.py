n = int(input("Tamanho dos vetores: "))
a = []
b = []
c = []

for i in range(n):
    valor = int(input(f"A[{i}]: "))
    a.append(valor)

for i in range(n):
    valor = int(input(f"B[{i}]: "))
    b.append(valor)

for i in range(n):
    c.append(a[i] + b[i])

print("Vetor C:", c)