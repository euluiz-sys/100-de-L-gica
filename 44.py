valor_inicial = int(input("Digite o primeiro Valor: "))
valor_final = int(input("Digite o último Valor: "))
incremento = int(input("Digite o incremento: "))
print("Contagem: ", end="")
contador = valor_inicial
while contador <= valor_final:
    print(f"{contador} ", end="")
    contador += incremento
print("Acabou!")