soma = 0
while True:
    numero = int(input("Digite um número (ou 1111 para parar): "))
    if numero == 1111:
        break
    soma += numero
print(f"O somatório de todos os números digitados é: {soma}")