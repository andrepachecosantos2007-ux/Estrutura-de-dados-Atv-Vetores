vet = []

for i in range(8):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)

x = int(input("Digite a posicao X (0 a 7): "))
y = int(input("Digite a posicao Y (0 a 7): "))

print("Soma:", vet[x] + vet[y])