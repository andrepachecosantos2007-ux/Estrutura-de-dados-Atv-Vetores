vet = []

for i in range(6):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)

print("Ordem inversa:")
for i in range(5, -1, -1):
    print(vet[i])