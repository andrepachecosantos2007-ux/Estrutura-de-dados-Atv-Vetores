vet = [1, 2, 4, 16, 32, 64, -128]

menor = vet[0]
maior = vet[0]

for i in range(len(vet)):
    if vet[i] < menor:
        menor = vet[i]
    if vet[i] > maior:
        maior = vet[i]

print("Menor:", menor)
print("Maior:", maior)