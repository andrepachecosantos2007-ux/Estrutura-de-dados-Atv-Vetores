vet = []
soma = 0
mult = 1

for i in range(5):
    valor = int(input(f"Elemento [{i}]: "))
    vet.append(valor)
    soma = soma + valor
    mult = mult * valor

print("Numeros:", vet)
print("Soma:", soma)
print("Multiplicacao:", mult)