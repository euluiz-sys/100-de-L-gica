nome = input("Digite o nome do cliente: ")
sexo = input("Digite o sexo do cliente (M/F): ").upper()
valor_compras = float(input("Digite o valor das compras: R$"))
if sexo == 'F':
    desconto = valor_compras * 0.13
elif sexo == 'M':
    desconto = valor_compras * 0.05
else:
    desconto = 0
valor_final = valor_compras - desconto
print(f"Olá, {nome}!")
print(f"O seu desconto foi de R${desconto:.2f}.")
print(f"O valor final a pagar é de R${valor_final:.2f}.")