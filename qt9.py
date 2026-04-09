temp = []
soma = 0

for i in range(365):
    valor = float(input(f"Temperatura do dia {i+1}: "))
    temp.append(valor)
    soma = soma + valor

media = soma / 365
print("Temperatura media:", media)

print("Temperaturas abaixo da media:")
for i in range(365):
    if temp[i] < media:
        print(f"Dia {i+1}: {temp[i]}")