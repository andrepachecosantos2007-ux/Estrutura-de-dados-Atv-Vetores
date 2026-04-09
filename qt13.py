idade = []
altura = []

for i in range(5):
    id = int(input(f"Pessoa {i+1} - Idade: "))
    al = float(input(f"Pessoa {i+1} - Altura: "))
    idade.append(id)
    altura.append(al)

soma_idade = 0
soma_altura = 0
mais_novo = idade[0]
mais_velho = idade[0]
mais_alto = altura[0]
mais_baixo = altura[0]

for i in range(5):
    soma_idade = soma_idade + idade[i]
    soma_altura = soma_altura + altura[i]
    if idade[i] < mais_novo:
        mais_novo = idade[i]
    if idade[i] > mais_velho:
        mais_velho = idade[i]
    if altura[i] > mais_alto:
        mais_alto = altura[i]
    if altura[i] < mais_baixo:
        mais_baixo = altura[i]

print("Media das idades:", soma_idade / 5)
print("Media das alturas:", soma_altura / 5)
print("Mais novo:", mais_novo)
print("Mais velho:", mais_velho)
print("Mais alto:", mais_alto)
print("Mais baixo:", mais_baixo)