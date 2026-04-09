vet = []
inv = []

for i in range(10):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)

for i in range(10):
    inv.append(vet[9 - i])

print("Vetor original:", vet)
print("Vetor invertido:", inv)