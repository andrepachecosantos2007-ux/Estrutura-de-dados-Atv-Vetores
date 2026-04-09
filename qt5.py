n = int(input("Quantos elementos? "))
vet = []

for i in range(n):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)

menor = vet[0]
maior = vet[0]

for i in range(n):
    if vet[i] < menor:
        menor = vet[i]
    if vet[i] > maior:
        maior = vet[i]

print("Menor:", menor)
print("Maior:", maior)