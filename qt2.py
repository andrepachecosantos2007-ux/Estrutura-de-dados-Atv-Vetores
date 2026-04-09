a = []
b = []

for i in range(10):
    valor = int(input(f"Digite o elemento {i}: "))
    a.append(valor)
    b.append(valor * valor)

print("Vetor original:", a)
print("Vetor quadrado:", b)