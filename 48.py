soma = 0
contador = 1
while contador <= 7:
    numero = int(input(f"Digite o {contador}º número inteiro: "))
    soma += numero
    contador += 1
print(f"O somatório de todos os 7 números é: {soma}")