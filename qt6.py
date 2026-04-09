vet = []
soma = 0

for i in range(50):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)
    soma = soma + valor

print("Soma total:", soma)