maior = 0
menor = 0
for contador in range(1, 9):
    preco = float(input(f"Digite o preço do {contador}º produto: R$"))
    if contador == 1:
        maior = preco
        menor = preco
    else:
        if preco > maior:
            maior = preco
        if preco < menor:
            menor = preco
print(f"O MAIOR preço digitado foi R${maior:.2f}")
print(f"O MENOR preço digitado foi R${menor:.2f}")